import numpy as np
from bb84_channel import generate_random_bits, encode_message, measure_message
from sifting_auditor import sift_keys
from eavesdropper_sim import intercept_resend

N = 256
p_eve = 0.0   # 0.0 = no Eve, 0.5 = half, 1.0 = Eve spies on every qubit

alice_bits  = generate_random_bits(N)
alice_bases = generate_random_bits(N)
bob_bases   = generate_random_bits(N)

circuits = encode_message(alice_bits, alice_bases)
circuits, intercepted = intercept_resend(circuits, p_eve)   # Eve's turn
bob_bits = measure_message(circuits, bob_bases)

alice_key, bob_key = sift_keys(alice_bases, bob_bases, alice_bits, bob_bits)
qber = np.mean(alice_key != bob_key) * 100

print("Eve spy level (p_eve):", p_eve)
print("Qubits sent:", N)
print("Sifted key length:", len(alice_key))
print("QBER:", round(qber, 1), "%")

if qber > 11:
    print("INTRUSION DETECTED - key thrown away!")
else:
    print("SAFE - key accepted")