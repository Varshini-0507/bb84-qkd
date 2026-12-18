import numpy as np
from qiskit import QuantumCircuit
from bb84_channel import generate_random_bits, measure_message

def intercept_resend(circuits, p_eve=1.0, backend=None):
    """Eve secretly opens some boxes on the way to Bob,
    looks inside, and sends Bob a NEW box with what she saw."""
    n = len(circuits)
    eve_bases = generate_random_bits(n)                # Eve guesses how to look
    intercepted = np.random.default_rng().random(n) < p_eve   # which boxes she grabs
    eve_bits = measure_message(circuits, eve_bases, backend)  # Eve looks inside

    new_circuits = []
    for i, qc in enumerate(circuits):
        if intercepted[i]:
            fresh = QuantumCircuit(1)      # Eve builds a new box...
            if eve_bits[i] == 1:
                fresh.x(0)                 # ...holding what she saw
            if eve_bases[i] == 1:
                fresh.h(0)                 # ...in her way of holding
            new_circuits.append(fresh)
        else:
            new_circuits.append(qc)        # untouched box goes through
    return new_circuits, intercepted