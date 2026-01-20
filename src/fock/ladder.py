import numpy as np

def create_particle(n_current):
    """Susskind Proof: a+ |n> = sqrt(n+1) |n+1>"""
    coeff = np.sqrt(n_current + 1)
    return n_current + 1, coeff

def annihilate_particle(n_current):
    """Susskind Proof: a- |n> = sqrt(n) |n-1>"""
    if n_current <= 0:
        return 0, 0
    coeff = np.sqrt(n_current)
    return n_current - 1, coeff