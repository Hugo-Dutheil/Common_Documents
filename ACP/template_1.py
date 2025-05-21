import numpy as np
import argparse
import matplotlib.pyplot as plt
from typing import Tuple


# 1. Total energy
def energy(config: np.ndarray) -> float:
    """Return nearest-neighbor energy."""
    return  # TODO


# 2. Initial Random Configuration
def initial_random(L: int) -> np.ndarray:
    """Returns a random configuration with density 1/2. Output shape (L, L)."""
    return  # TODO


# 3. Swap proposal
def propose_move(config: np.ndarray) -> Tuple[int, int, int, int]:
    """Return a random occupied site (i1,j1) and a random empty site (i2,j2) to swap.
    The output should be a tuple of four integers (i1, j1, i2, j2).
    """
    i1,j1 = # TODO
    i2,j2 = # TODO
    return int(i1), int(j1), int(i2), int(j2)


# 4. Local energy change
def delta_energy(
    config: np.ndarray, i1: int, j1: int, i2: int, j2: int, 
) -> float:
    """Energy change for the swap of (i1,j1) and (i2,j2)."""
    return # TODO


# 5. Metropolis acceptance
def accept_move(delta_E: float, beta: float) -> bool:
    """Metropolis accept/reject."""
    return # TODO


# 6. Structure factor
def structure_factor(config: np.ndarray) -> float:
    """Return S(pi, pi)."""
    return # TODO


# 7. Single sweep
def metropolis_sweep(config: np.ndarray, beta: float) -> float:
    """Perform L**2 swap proposals; return acceptance fraction. 
    Return the config after the sweep and the fraction of accepted moves."""
    
    return new_config, accept_ratio



# Run Monte Carlo chains and collect averages
def run_mc(L: int, T: float, n_eq: int, n_meas: int, n_chains: int = 5):
    """Run the MCMC simulation and return averages.
    Args:
        L: Lattice size.
        T: Temperature.
        n_eq: Number of equilibration sweeps.
        n_meas: Number of measurement sweeps.
        n_chains: Number of chains to run.
    Returns:
        mean_E: Mean energy.
        err_E: Error in energy.
        mean_S: Mean structure factor.
        err_S: Error in structure factor.
    """
    
    # TODO: Implement the run_mc function
    return mean_E, err_E, mean_S, err_S,


# Command-line interface and custom temperature scan plot
if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Run canonical checkerboard lattice gas"
    )
    parser.add_argument("L", type=int, help="lattice size")
    parser.add_argument("T", type=float, help="temperature")
    parser.add_argument("n_eq", type=int, help="equilibration sweeps")
    parser.add_argument("n_meas", type=int, help="number of measurements")
    parser.add_argument("out", type=str, help="output file")
    args = parser.parse_args()

    L = args.L
    T = args.T
    n_eq = args.n_eq
    n_meas = args.n_meas
    n_chains = 5 # Increase if needed


    mean_E, err_E, mean_S, err_S = run_mc(L, T, n_eq, n_meas, n_chains)
    header = "E_mean E_err S_mean S_err"
    data = np.array([mean_E, err_E, mean_S, err_S])
    np.savetxt(args.out, data, header=header)
