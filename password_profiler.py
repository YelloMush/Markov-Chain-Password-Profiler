import json
import math
from collections import defaultdict

def build_transition_matrix(passwords):
    """
    1. Takes a list of sample passwords and builds a 1st-order Markov 
       transition matrix for character sequences.
    """
    transitions = defaultdict(lambda: defaultdict(int))
    
    for pwd in passwords:
        if not pwd:
            continue
        for i in range(len(pwd) - 1):
            curr_char = pwd[i]
            next_char = pwd[i+1]
            transitions[curr_char][next_char] += 1
            
    # Convert transition counts to probabilities
    transition_matrix = defaultdict(dict)
    for curr_char, next_chars in transitions.items():
        total_transitions = sum(next_chars.values())
        for next_char, count in next_chars.items():
            transition_matrix[curr_char][next_char] = count / total_transitions
            
    return transition_matrix

def calculate_sequence_probability(password, transition_matrix):
    """
    2. Takes a user-inputted string and calculates the probability of that 
       sequence occurring based on the transition matrix.
       Returns a tuple of (overall_probability, list_of_transition_probabilities).
    """
    if len(password) < 2:
        return 0.0, [] # Base probability for a single char sequence without starting tokens
        
    probability = 1.0
    transition_probs = []
    for i in range(len(password) - 1):
        curr_char = password[i]
        next_char = password[i+1]
        
        # If the transition exists in the matrix, multiply the probability
        if curr_char in transition_matrix and next_char in transition_matrix[curr_char]:
            prob = transition_matrix[curr_char][next_char]
            probability *= prob
            transition_probs.append({f"{curr_char}->{next_char}": prob})
        else:
            # If transition never occurred in training data, the probability is 0
            transition_probs.append({f"{curr_char}->{next_char}": 0.0})
            probability = 0.0
            
    return probability, transition_probs
    
def calculate_shannon_entropy(password):
    """
    3. Calculates the Shannon Entropy of the string using the formula H(X) = -sum(P(x) * log2(P(x)))
    """
    if not password:
        return 0.0
        
    char_counts = defaultdict(int)
    for char in password:
        char_counts[char] += 1
        
    length = len(password)
    entropy = 0.0
    
    for count in char_counts.values():
        probability = count / length
        entropy -= probability * math.log2(probability)
        
    return entropy
    
DEFAULT_PASSWORDS = [
    "123456", "password", "12345678", "qwerty", "123456789", "12345", "1234", "111111", "1234567", "dragon",
    "123123", "baseball", "monkey", "letmein", "football", "shadow", "mustang", "trustno1", "michael", "superman",
    "iloveyou", "admin", "1234567890", "qwertyuiop", "12345678910", "123456789012", "password123", "1234567890a", "abc123", "123456a",
    "12345678a", "1234567a", "12345678901", "1234567890123", "password1", "12345678901234", "123456789012345", "1234567890123456", "11111111", "12345678901234567",
    "hello", "computer", "iloveyou1", "secret", "qazwsx", "1234567890!", "123456789!", "123456!", "mypassword", "princess",
    "rocky", "starwars", "marines", "freedom", "matrix", "welcome", "1234567890qaz", "qwertyui", "123123123", "111111111",
    "ashley", "jessica", "joshua", "amanda", "matthew", "andrew", "daniel", "anthony", "joseph", "william",
    "hunter", "jordan", "taylor", "morgan", "cameron", "alexis", "sydney", "lauren", "hailey", "kayla",
    "123456789012345678", "1234567890123456789", "12345678901234567890", "123456789012345678901", "1234567890123456789012", "12345678901234567890123", "123456789012345678901234", "1234567890123456789012345", "12345678901234567890123456", "123456789012345678901234567"
]

def profile_password(password, sample_passwords=None):
    """
    Main function to profile a string and return results as a clean JSON dictionary.
    """
    if sample_passwords is None:
        # Create a mock list of 100 common passwords to start
        sample_passwords = DEFAULT_PASSWORDS
        
    matrix = build_transition_matrix(sample_passwords)
    prob_score, transition_probs = calculate_sequence_probability(password, matrix)
    entropy_val = calculate_shannon_entropy(password)
    
    result = {
        "overall_probability_score": prob_score,
        "entropy_value": entropy_val,
        "transition_probabilities": transition_probs
    }
    
    return json.dumps(result, indent=4)

if __name__ == "__main__":
    import sys
    
    # Optional command line argument for test string
    test_pwd = sys.argv[1] if len(sys.argv) > 1 else "password123"
    print(f"Profiling password: '{test_pwd}'")
    print(profile_password(test_pwd))
