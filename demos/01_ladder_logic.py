from fock.ladder import create_particle

def test_ladder():
    print("--- Ladder Operator Scaling Test ---")
    n = 0
    for _ in range(5):
        n_new, coeff = create_particle(n)
        print(f"State |{n}> --(a+)--> {coeff:.3f} * |{n_new}>")
        n = n_new

if __name__ == "__main__":
    test_ladder()