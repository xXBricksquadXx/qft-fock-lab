import numpy as np
import matplotlib.pyplot as plt
from fock.field_op import FieldSynthesizer

def run_fock_visual():
    x = np.linspace(-5, 5, 1000)
    # Scenario: 3 particles in mode 0, 1 particle in mode 2
    occupations = [3, 0, 1, 0, 0] 
    
    field = FieldSynthesizer.build_field_operator(x, occupations)
    density = np.abs(field)**2

    plt.style.use('dark_background')
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))

    ax1.plot(x, field.real, label="Field Re[Ψ(x)]", color='#00ffcc')
    ax1.set_title("The Quantum Field (Sum of Modes)")
    ax1.legend()

    ax2.fill_between(x, density, color='magenta', alpha=0.4)
    ax2.plot(x, density, color='magenta', label=r"Density $\langle \Psi^\dagger\Psi \rangle$")
    ax2.set_title(f"Observable Density (Total N = {sum(occupations)})")
    ax2.legend()
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    run_fock_visual()