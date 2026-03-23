from dataclasses import dataclass
from typing import Dict

import numpy as np


@dataclass
class SimulationResult:
    mean: float
    std: float
    n: int


def run_simulation_stub(seed: int = 42, n: int = 1000) -> SimulationResult:
    """Numerical placeholder until equation-compiled solvers are integrated."""
    rng = np.random.default_rng(seed)
    values = rng.normal(loc=0.0, scale=1.0, size=n)
    return SimulationResult(mean=float(values.mean()), std=float(values.std()), n=n)
