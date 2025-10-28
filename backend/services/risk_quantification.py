import random

def run_monte_carlo_simulation(iterations: int = 10000):
    """
    Runs a mocked Monte Carlo simulation to generate a risk distribution.
    """
    distribution = [random.gauss(100, 10) for _ in range(iterations)]
    return {"risk_distribution": distribution}
