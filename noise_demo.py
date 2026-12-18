import numpy as np
import matplotlib.pyplot as plt
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error, ReadoutError
from bb84_channel import generate_random_bits, encode_message, measure_message
from sifting_auditor import sift_keys
from eavesdropper_sim import intercept_resend

N = 256
TRIALS = 20

def make_noisy_backend(p_gate=0.02, p_read=0.02):
    # A "shaky" quantum computer: gates and readings sometimes go wrong
    nm = NoiseModel()
    nm.add_all_qubit_quantum_error(depolarizing_error(p_gate, 1), ["x", "h"])
    nm.add_all_qubit_readout_error(
        ReadoutError([[1 - p_read, p_read], [p_read, 1 - p_read]])
    )
    return AerSimulator(noise_model=nm)

def average_qber(backend, p_eve):
    results = []
    for _ in range(TRIALS):
        alice_bits  = generate_random_bits(N)
        alice_bases = generate_random_bits(N)
        bob_bases   = generate_random_bits(N)
        circuits = encode_message(alice_bits, alice_bases)
        circuits, _ = intercept_resend(circuits, p_eve, backend)
        bob_bits = measure_message(circuits, bob_bases, backend)
        a_key, b_key = sift_keys(alice_bases, bob_bases, alice_bits, bob_bits)
        results.append(np.mean(a_key != b_key) * 100)
    return np.mean(results)

ideal = AerSimulator()
noisy = make_noisy_backend()

scenarios = [
    ("Ideal, no Eve",   ideal, 0.0),
    ("Noisy, no Eve",   noisy, 0.0),
    ("Ideal, Eve=100%", ideal, 1.0),
    ("Noisy, Eve=100%", noisy, 1.0),
]

names, values = [], []
for name, backend, p in scenarios:
    q = average_qber(backend, p)
    verdict = "ABORT - INTRUSION" if q > 11 else "ACCEPT KEY"
    print(f"{name:18s} QBER = {q:5.1f} %   -> {verdict}")
    names.append(name)
    values.append(q)

plt.bar(names, values, color=["green", "orange", "red", "darkred"])
plt.axhline(11, color="black", linestyle=":", label="11% security threshold")
plt.ylabel("Average QBER (%)")
plt.title("BB84: Hardware noise vs Eavesdropper")
plt.xticks(rotation=15)
plt.legend()
plt.tight_layout()
plt.savefig("plots/noise_vs_attack.png", dpi=200)
plt.show()