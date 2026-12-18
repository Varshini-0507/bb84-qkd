import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

rng = np.random.default_rng()

def generate_random_bits(n):
    """Return n random 0/1 values (used for bits and for bases)."""
    return rng.integers(0, 2, n)

def encode_message(bits, bases):
    """Alice: encode each bit into one qubit.
    basis 0 = Z basis (|0>, |1>), basis 1 = X basis (|+>, |->)."""
    circuits = []
    for bit, basis in zip(bits, bases):
        qc = QuantumCircuit(1)
        if bit == 1:
            qc.x(0)      # bit 1 -> |1>
        if basis == 1:
            qc.h(0)      # rotate into X basis: |+> or |->
        circuits.append(qc)
    return circuits

def measure_message(circuits, bases, backend=None):
    """Bob: measure each qubit in his own random basis, 1 shot per qubit."""
    if backend is None:
        backend = AerSimulator()
    measured = []
    for qc, basis in zip(circuits, bases):
        m = qc.copy()
        if basis == 1:
            m.h(0)       # undo the X basis so we can measure in Z
        m.measure_all()
        measured.append(m)
    result = backend.run(measured, shots=1).result()
    bits = []
    for i in range(len(measured)):
        counts = result.get_counts(i)
        bits.append(int(list(counts.keys())[0]))
    return np.array(bits)