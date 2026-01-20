from fock.oscillators import MultiOscillatorSystem
import matplotlib.pyplot as plt

def run_interlude():
    # Define 5 modes (frequencies) - like Susskind's violin string harmonics
    freqs = [1.0, 2.0, 3.0, 4.0, 5.0]
    system = MultiOscillatorSystem(freqs)
    
    # State A: Everything in Vacuum (|0,0,0,0,0>)
    vacuum_occupations = [0, 0, 0, 0, 0]
    e_vac = system.total_system_energy(vacuum_occupations)
    
    # State B: Excited Field (|2, 0, 1, 0, 0>)
    # (2 particles in mode 1, 1 particle in mode 3)
    excited_occupations = [2, 0, 1, 0, 0]
    e_excited = system.total_system_energy(excited_occupations)
    
    print(f"Zero-Point (Vacuum) Energy: {e_vac}")
    print(f"Excited State Total Energy: {e_excited}")
    
    # Charting the 'Occupation' vs 'Energy Contribution'
    plt.style.use('dark_background')
    plt.bar(range(len(freqs)), [f*n for f, n in zip(freqs, excited_occupations)], color='cyan')
    plt.title("Energy Contribution per Oscillator Mode")
    plt.xlabel("Mode Index (i)")
    plt.ylabel("Energy (ω_i * n_i)")
    plt.show()

if __name__ == "__main__":
    run_interlude()