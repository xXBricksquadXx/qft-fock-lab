import numpy as np

class HarmonicOscillator:
    def __init__(self, omega, mass=1.0):
        self.omega = omega
        self.m = mass
        # Energy level: E = hbar * omega * (n + 1/2)
        # We assume hbar = 1 for the lab
        
    def energy_at_level(self, n):
        """Total energy of this specific oscillator at occupation n."""
        return self.omega * (n + 0.5)

class MultiOscillatorSystem:
    def __init__(self, frequencies):
        """A collection of oscillators (like harmonics on a violin string)."""
        self.modes = [HarmonicOscillator(w) for w in frequencies]
        
    def total_system_energy(self, occupation_numbers):
        """
        The Hamiltonian of the field: H = sum( omega_i * (n_i + 1/2) )
        """
        energy = 0
        for osc, n in zip(self.modes, occupation_numbers):
            energy += osc.energy_at_level(n)
        return energy