import numpy as np
import matplotlib.pyplot as plt
from bb84_channel import generate_random_bits, encode_message, measure_message
from sifting_auditor import sift_keys
from eavesdropper_sim import intercept_resend

N = 256
TRIALS = 20                          # repeat each test 20 times
p_values = [0.0, 0.25, 0.5, 0.75, 1.0]

avg_qber = []
for p in p_values:
    results = []
    for _ in range(TRIALS):
        alice_bits  = generate_random_bits(N)
        alice_bases = generate_random_bits(N)
        bob_bases   = generate_random_bits(N)
        circuits = encode_message(alice_bits, alice_bases)
        circuits, _ = intercept_resend(circuits, p)
        bob_bits = measure_message(circuits, bob_bases)
        a_key, b_key = sift_keys(alice_bases, bob_bases, alice_bits, bob_bits)
        results.append(np.mean(a_key != b_key) * 100)
    avg_qber.append(np.mean(results))
    print("p_eve =", p, "-> average QBER =", round(avg_qber[-1], 1), "%")

plt.plot([p * 100 for p in p_values], avg_qber, "o-", label="Measured (simulation)")
plt.plot([p * 100 for p in p_values], [25 * p for p in p_values], "--", label="Theory (25% x p_eve)")
plt.axhline(11, color="red", linestyle=":", label="11% security threshold")
plt.xlabel("Eve's interception rate (%)")
plt.ylabel("QBER (%)")
plt.title("BB84: QBER vs Eavesdropping")
plt.legend()
plt.savefig("plots/qber_vs_p_eve.png", dpi=200)
plt.show()