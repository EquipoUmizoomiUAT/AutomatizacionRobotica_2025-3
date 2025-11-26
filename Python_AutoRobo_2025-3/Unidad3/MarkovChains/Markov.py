import random


def generate_markov_chain_model():
    """
    Defines and returns a simple Markov Chain model.
    The model is a dictionary where keys are states and values are dictionaries
    of next states and their transition probabilities.
    """
    # Example: A simple weather model (Sunny, Rainy, Cloudy)
    model = {
        'Sunny': {'Sunny': 0.6, 'Cloudy': 0.3, 'Rainy': 0.1},
        'Cloudy': {'Sunny': 0.2, 'Cloudy': 0.5, 'Rainy': 0.3},
        'Rainy': {'Sunny': 0.1, 'Cloudy': 0.4, 'Rainy': 0.5}
    }
    return model


def get_next_state(model, current_state):
    """
    Randomly selects the next state based on the current state's probabilities.

    Args:
        model (dict): The Markov Chain model.
        current_state (str): The current state in the chain.

    Returns:
        str: The next state chosen randomly based on probabilities.
    """
    if current_state not in model:
        raise ValueError(f"State '{current_state}' not found in the model.")

    # Get the dictionary of next states and their probabilities
    next_states_prob = model[current_state]

    # Extract the states and their corresponding weights (probabilities)
    states = list(next_states_prob.keys())
    weights = list(next_states_prob.values())

    # Use random.choices to select a state based on the weights
    # It returns a list, so we take the first (and only) element
    next_state = random.choices(states, weights=weights, k=1)[0]

    return next_state


def simulate_markov_chain(model, start_state, num_steps):
    """
    Simulates a Markov Chain for a given number of steps.

    Args:
        model (dict): The Markov Chain model.
        start_state (str): The initial state of the chain.
        num_steps (int): The number of steps to simulate.

    Returns:
        list: A list of states representing the simulated sequence.
    """
    if start_state not in model:
        raise ValueError(f"Start state '{start_state}' not in the model.")

    chain = [start_state]
    current_state = start_state

    for _ in range(num_steps - 1):
        current_state = get_next_state(model, current_state)
        chain.append(current_state)

    return chain


# --- Main Execution ---

if __name__ == "__main__":
    # 1. Define the model
    weather_model = generate_markov_chain_model()

    print("Markov Chain Model:")
    for state, transitions in weather_model.items():
        print(f"  {state}: {transitions}")

    # 2. Simulate the chain
    START_STATE = 'Sunny'
    NUM_STEPS = 20

    print(f"\nSimulating a Markov Chain starting from '{START_STATE}' for {NUM_STEPS} steps...")

    try:
        simulation_result = simulate_markov_chain(weather_model, START_STATE, NUM_STEPS)
        print("\nSimulation Result:")
        print(" -> ".join(simulation_result))
    except ValueError as e:
        print(f"Error: {e}")