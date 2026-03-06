/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,ts,jsx,tsx}"],
  theme: {
    extend: {
      fontFamily: {
        mono: ['"JetBrains Mono"', "monospace"],
      },
      colors: {
        brutal: {
          bg: "#0a0a0a",
          red: "#ff003c",
          green: "#39ff14",
          dim: "#1a1a1a",
          text: "#e0e0e0",
        },
      },
    },
  },
  plugins: [],
};
