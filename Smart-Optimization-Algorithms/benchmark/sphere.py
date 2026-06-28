"""
Sphere Benchmark Function

Global optimum:
    f(x)=0

Position:
    x=[0,0,...,0]
"""

import numpy as np


def sphere(x):
    """
    Sphere Function

    Parameters
    ----------
    x : numpy.ndarray

    Returns
    -------
    float
    """
    return np.sum(x ** 2)