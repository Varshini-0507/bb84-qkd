import numpy as np
from bb84_channel import generate_random_bits, encode_message, measure_message
from sifting_auditor import sift_keys

N = 512            # more qubits -> a longer key
rng = np.random.default_rng()

# 1. Run BB84 with no Eve
alice_bits  = generate_random_bits(N)
alice_bases = generate_random_bits(N)
bob_bases   = generate_random_bits(N)
circuits = encode_message(alice_bits, alice_bases)
bob_bits = measure_message(circuits, bob_bases)
a_key, b_key = sift_keys(alice_bases, bob_bases, alice_bits, bob_bits)

# 2. Compare 25% of the key in public to check for Eve
k = len(a_key) // 4
check = rng.choice(len(a_key), k, replace=False)
qber = np.mean(a_key[check] != b_key[check]) * 100
print("Sifted key length:", len(a_key))
print("QBER on check bits:", round(qber, 1), "%")
if qber > 11:
    print("INTRUSION DETECTED - no key, no message.")
    raise SystemExit

# 3. Throw away the bits we compared in public (Eve could have seen them)
keep = np.ones(len(a_key), dtype=bool)
keep[check] = False
a_final = a_key[keep]
b_final = b_key[keep]
print("Final secret key length:", len(a_final))

# 4. Turn a message into bits
message = "HELLO QKD"
msg_bits = np.array([int(b) for ch in message for b in format(ord(ch), "08b")])
if len(msg_bits) > len(a_final):
    raise SystemExit("Key too short for this message!")

# 5. Alice locks the message with XOR, Bob unlocks it with his key
cipher = msg_bits ^ a_final[:len(msg_bits)]
decoded = cipher ^ b_final[:len(msg_bits)]

def bits_to_text(bits):
    return "".join(chr(int("".join(map(str, bits[i:i+8])), 2)) for i in range(0, len(bits), 8))

print("Original message :", message)
print("Locked (cipher)  :", "".join(map(str, cipher[:32])), "...")
print("Bob decrypts to  :", bits_to_text(decoded)) 