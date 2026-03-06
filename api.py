from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Union
import asyncio
from password_profiler import build_transition_matrix, calculate_sequence_probability, calculate_shannon_entropy, DEFAULT_PASSWORDS

app = FastAPI(title="Markov Chain Password Profiler API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pre-compute the matrix once at startup to avoid re-calculating on every request
# This ensures the endpoint is optimized for rapid, keystroke-by-keystroke requests
transition_matrix = build_transition_matrix(DEFAULT_PASSWORDS)

class PasswordRequest(BaseModel):
    password: str

@app.post("/api/profile")
async def profile_password_api(request: PasswordRequest):
    """
    Lightweight asynchronous API endpoint to profile a password.
    Accepts a POST request with a JSON payload containing a `password` string.
    Returns the entropy score, Markov probability, and an array of individual character transition probabilities.
    """
    password = request.password
    
    # We use asyncio.to_thread to run CPU-bound calculations in background threads
    # This ensures we don't block the main event loop during rapid keystroke-by-keystroke requests
    prob_score, transition_probs = await asyncio.to_thread(
        calculate_sequence_probability, 
        password, 
        transition_matrix
    )
    
    entropy_val = await asyncio.to_thread(calculate_shannon_entropy, password)
    
    return {
        "entropy_score": entropy_val,
        "markov_probability": prob_score,
        "transition_probabilities": transition_probs
    }

if __name__ == "__main__":
    import uvicorn
    # Run the server with uvicorn
    uvicorn.run("api:app", host="0.0.0.0", port=8000, reload=True)
