def sift_keys(alice_bases, bob_bases, alice_bits, bob_bits):
    """Keep only positions where Alice and Bob used the same basis."""
    keep = alice_bases == bob_bases
    return alice_bits[keep], bob_bits[keep]