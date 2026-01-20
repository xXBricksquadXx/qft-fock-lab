import numpy as np
import matplotlib.pyplot as plt
from fock.oscillators import MultiOscillatorSystem
from fock.field_op import FieldSynthesizer

def run_boson_lab():
    x = np.linspace(-5, 5, 1000)
    # Define a system with 5 harmonic modes
    system = MultiOscillatorSystem(frequencies=[1, 4, 9, 16, 25])
    
    # BOSON PROPERTY: We can have many particles (n=10) in the same low energy mode
    # or spread them across high energy modes.
    occupations = [10, 0, 2, 0, 0] 
    
    field = FieldSynthesizer.build_field_observable(x, system, occupations)
    density = np.abs(field)**2

    plt.style.use('dark_background')
    plt.figure(figsize=(10, 5))
    plt.fill_between(x, density, color='#ff007f', alpha=0.3, label='Particle Density')
    plt.plot(x, density, color='#ff007f', lw=2)
    plt.title(f"Bosonic Field Density: Total N = {sum(occupations)}")
    plt.xlabel("Space (x)")
    plt.ylabel(r"$\langle \Psi^\dagger(x)\Psi(x) \rangle$")
    plt.legend()
    plt.show()

if __name__ == "__main__":
    run_boson_lab()