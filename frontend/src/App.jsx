import React, { useState, useEffect, useRef, useMemo } from 'react';
import debounce from 'lodash.debounce';
import { LineChart, Line, YAxis, ResponsiveContainer } from 'recharts';

export default function App() {
  const [inputVal, setInputVal] = useState('');
  const [chartData, setChartData] = useState([]);
  const [currentMetrics, setCurrentMetrics] = useState({ entropy: 0, prob: 0, transitions: [] });

  const fetchProfile = async (text) => {
    if (!text) return;
    try {
      const res = await fetch('http://localhost:8000/api/profile', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ password: text })
      });
      const data = await res.json();
      setCurrentMetrics({ 
        entropy: data.entropy_score, 
        prob: data.markov_probability,
        transitions: data.transition_probabilities || []
      });
      
      setChartData(prev => {
        const newData = [...prev, { 
          time: prev.length, 
          entropy: data.entropy_score 
        }];
        if (newData.length > 60) return newData.slice(-60);
        return newData;
      });
    } catch (e) {
      console.error(e);
    }
  };

  const debouncedFetch = useRef(debounce(fetchProfile, 150)).current;

  useEffect(() => {
    debouncedFetch(inputVal);
    return () => debouncedFetch.cancel();
  }, [inputVal, debouncedFetch]);

  // Determine glow color based on the current entropy score.
  // Entropy typically ranges from 0 to ~5.
  const currentColor = useMemo(() => {
    const e = currentMetrics.entropy;
    if (!inputVal) return '#333333'; // muted when empty
    if (e < 2.0) return '#ff003c'; // brutal red
    if (e < 3.5) return '#ffcc00'; // brutal yellow
    return '#39ff14'; // neon green
  }, [currentMetrics.entropy, inputVal]);

  return (
    <div className="min-h-screen w-full bg-brutal-bg text-brutal-text flex flex-col items-center justify-center p-8 relative overflow-hidden">
      
      {/* HUD Info */}
      <div className="absolute top-6 left-6 text-xs text-[#333] tracking-widest pointer-events-none">
        MARKOV_PROFILER_V1
      </div>

      <div className="absolute top-6 right-6 text-xs tracking-widest text-right flex flex-col gap-1 pointer-events-none transition-colors duration-500" style={{ color: currentColor }}>
        <span>ENTROPY: {currentMetrics.entropy.toFixed(4)}</span>
        <span>PROB: {currentMetrics.prob.toExponential(4)}</span>
      </div>

      <div className="w-full max-w-5xl flex flex-col items-center gap-12 z-10 w-full mt-12 pr-4 pl-4">
        {/* Main Input */}
        <input 
          autoFocus
          className="w-full text-6xl md:text-8xl text-center font-bold tracking-widest bg-transparent border-none placeholder-[#1a1a1a] transition-all duration-300"
          style={{ 
            color: currentColor, 
            textShadow: inputVal ? `0 0 30px ${currentColor}50` : 'none' 
          }}
          placeholder="TYPE_HERE"
          value={inputVal}
          onChange={(e) => setInputVal(e.target.value)}
          spellCheck={false}
          autoComplete="off"
        />

        {/* Dynamic Glowing Line Chart */}
        <div className="w-full h-64 mt-8 transition-all duration-500 opacity-90" style={{ filter: inputVal ? `drop-shadow(0 0 20px ${currentColor}60)` : 'none' }}>
          <ResponsiveContainer width="100%" height="100%">
            <LineChart data={chartData}>
              <defs>
                <linearGradient id="colorEntropy" x1="0" y1="1" x2="0" y2="0">
                  {/* Maps roughly to YAxis domain 0 -> 5 */}
                  <stop offset="0%" stopColor="#ff003c" stopOpacity={1}/>
                  <stop offset="60%" stopColor="#ffcc00" stopOpacity={1}/>
                  <stop offset="100%" stopColor="#39ff14" stopOpacity={1}/>
                </linearGradient>
              </defs>
              <YAxis domain={[0, 5]} hide />
              <Line 
                type="monotone" 
                dataKey="entropy" 
                stroke="url(#colorEntropy)" 
                strokeWidth={6} 
                dot={false}
                isAnimationActive={false}
                strokeLinecap="round"
              />
            </LineChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
}
