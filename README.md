# Markov Chain Password Profiler

A full-stack, real-time password analysis tool that calculates the statistical probability and Shannon Entropy of your password using a 1st-order Markov Chain model.

## Aesthetic

The frontend is built with a brutalist, minimalist cybersecurity terminal vibe featuring a dark mode UI, glowing Recharts visualization, and zero standard UI buttons. Everything is driven entirely by keystrokes.

## Features

- **Real-Time Analysis**: As you type, the frontend debounces your input and queries the asynchronous FastAPI backend.
- **Markov Chain Probability**: Evaluates your password sequence against a transition matrix built from a dataset of common passwords. Returns the overall mathematical sequence probability and individual character transition probabilities.
- **Shannon Entropy**: Calculates the entropy score of the password.
- **Dynamic Glowing Data Visualization**: A responsive line chart maps your entropy over time. The glow shifts from a brutal red (low entropy) to neon green (high mathematical complexity).

## Tech Stack

- **Backend**: Python, FastAPI, Uvicorn, asyncio
- **Frontend**: React (Vite), Tailwind CSS, Recharts, lodash.debounce

## How to Run

### Backend

1. Open a terminal and navigate to the root directory.
2. Install the requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the FastAPI server:
   ```bash
   python api.py
   ```
   _The server runs on http://localhost:8000._

### Frontend

1. Open a new terminal and navigate to the `frontend/` directory.
2. Install the dependencies:
   ```bash
   npm install
   ```
3. Start the Vite development server:
   ```bash
   npm run dev
   ```
   _The client runs on http://localhost:5173._
