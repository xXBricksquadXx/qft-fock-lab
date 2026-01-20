import numpy as np
from .oscillators import MultiOscillatorSystem

class FieldSynthesizer:
    @staticmethod
    def get_spatial_mode(x_grid, mode_index, omega, L=10):
        """
        Relates Frequency (omega) to Spatial Wavefunction (psi).
        Susskind (15:40): Higher frequencies = higher spatial harmonics.
        """
        # Simplification: wavelength scales inversely with sqrt(omega)
        k = np.sqrt(omega) 
        return np.sqrt(2/L) * np.sin(k * (x_grid + L/2))

    @staticmethod
    def build_field_observable(x_grid, system: MultiOscillatorSystem, occupations):
        """
        The Bridge: Takes the Oscillator System and 'projects' it into space.
        Psi(x) = sum( sqrt(n_i) * psi_i(x) )
        """
        field_profile = np.zeros_like(x_grid, dtype=complex)
        
        for i, (osc, n) in enumerate(zip(system.modes, occupations)):
            if n > 0:
                mode_shape = FieldSynthesizer.get_spatial_mode(x_grid, i, osc.omega)
                # Scaling by sqrt(n) per the Bosonic ladder operator result
                field_profile += np.sqrt(n) * mode_shape
                
        return field_profile