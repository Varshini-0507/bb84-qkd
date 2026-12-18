# BB84 Quantum Key Distribution & Eavesdropper Detection Simulator

**Quantum Computing Virtual Internship Project (Intermediate Level)**
**Author:** Varshini.R  |  **Tools:** Python, Qiskit, Qiskit Aer, NumPy, Matplotlib

---

## 1. Problem Statement
Modern encryption (RSA, Diffie-Hellman, ECC) depends on maths problems that are hard for today's computers, but a future quantum computer running Shor's algorithm could break them. Also, on a normal fibre cable, an attacker can copy the signal without leaving any trace.

**Goal:** build a simulator of the **BB84 quantum key distribution (QKD)** protocol that lets two people (Alice and Bob) create a shared secret key and **automatically detect an eavesdropper (Eve)**.

## 2. What this project does
- Alice encodes random bits into qubits using two bases (Z and X)
- Bob measures each qubit in a random basis (1 shot per qubit)
- Alice and Bob keep only the bits where their bases matched (sifting)
- Eve performs an intercept-resend attack; the error rate (QBER) reveals her
- Hardware noise is simulated to show how harmless noise differs from an attack
- The final key encrypts and decrypts a message with a one-time pad (XOR)

## 3. Quantum concepts used
| Concept | Meaning in this project |
|---|---|
| Qubit | The carrier of each secret bit |
| Z basis (\|0>, \|1>) and X basis (\|+>, \|->) | The two "ways of holding" a qubit that cannot be measured together |
| Hadamard (H) gate | Rotates a qubit between the Z basis and the X basis |
| X gate | Flips \|0> to \|1> so that a bit value of 1 can be encoded |
| Measurement | Reading a qubit. A wrong-basis reading gives a random result and disturbs the state |
| No-cloning theorem | Eve cannot copy an unknown qubit, so she must measure it and risk disturbing it |
| QBER | Quantum Bit Error Rate: the percentage of mismatched bits in the sample Alice and Bob compare |

## 4. How the protocol works
```
Alice: random bits + random bases  -->  encode as qubits
                                              |
                                        (Eve may intercept)
                                              |
Bob: random bases  -->  measure each qubit (1 shot each)
                                              |
Alice and Bob announce bases publicly (not the bit values)
                                              |
Keep only matching-basis positions  -->  sifted key (about 50%)
                                              |
Compare a sample of the key  -->  QBER
        QBER > 11%  -->  intrusion detected, abort
        QBER <= 11% -->  discard the sample bits, use the rest as the secret key
```

**Circuit example** (Alice's first qubit, bit 1 in the Z basis):

![Circuit example](plots/circuit_example.png)

## 5. Project structure
| File | Purpose |
|---|---|
| `bb84_channel.py` | Alice's encoder and Bob's receiver |
| `sifting_auditor.py` | Basis sifting |
| `eavesdropper_sim.py` | Eve's intercept-resend attack |
| `main.py` | Runs one BB84 session and prints the QBER and verdict |
| `sweep_plot.py` | QBER vs. Eve interception rate graph |
| `noise_demo.py` | Hardware noise vs. attack comparison |
| `otp_demo.py` | One-time pad encryption demo |
| `requirements.txt` | Python libraries needed |
| `plots/` | Graphs and screenshots |

## 6. How to run
```
python -m venv venv
venv\Scripts\activate        (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
python main.py
python sweep_plot.py
python noise_demo.py
python otp_demo.py
```
Edit `p_eve` in `main.py` (0.0, 0.5 or 1.0) to set how often Eve spies. Close each graph window after viewing it, or the next script will wait.

## 7. Results

### 7.1 No eavesdropper (p_eve = 0.0)
256 qubits were sent and about half survived sifting. Alice's and Bob's keys were identical, QBER was 0.0%, and the key was accepted.

![No Eve](plots/run_no_eve.png)

### 7.2 Eve intercepts every qubit (p_eve = 1.0)
QBER rose to about 25% (this single run gave **31.7%**), well above the 11% threshold, so the intrusion alarm fired.

![Eve full](plots/run_eve_full.png)

### 7.3 Eve intercepts half the qubits (p_eve = 0.5)
QBER was about 12.5% in theory (this run gave **13.3%**), still above the 11% threshold.

![Eve half](plots/run_eve_half.png)

### 7.4 QBER vs. interception rate (averaged over 20 trials per point)
The measured line follows the theoretical line QBER = 25% x p_eve, and crosses the 11% threshold at about 44% interception.

![QBER vs p_eve](plots/qber_vs_p_eve.png)

### 7.5 Hardware noise vs. attack
A noise model with 2% gate error and 2% readout error was added.

| Scenario | Average QBER | Decision |
|---|---|---|
| Ideal channel, no Eve | 0.0 % | Accept key |
| Noisy channel, no Eve | 3.5 % | Accept key |
| Ideal channel, Eve = 100% | 25.5 % | Abort, intrusion |
| Noisy channel, Eve = 100% | 28.1 % | Abort, intrusion |

![Noise vs attack](plots/noise_vs_attack.png)

### 7.6 Secret message with a one-time pad
After a clean BB84 run (263 sifted bits), 25% of the key was compared in public (QBER 0.0%) and discarded, leaving a **198-bit secret key**. The message `HELLO QKD` was locked with XOR and Bob decrypted it correctly.

![One-time pad](plots/otp_output.png)

## 8. Observations and learnings
- About 50% of the qubits survive sifting, because Alice and Bob pick the same basis half the time.
- Single runs vary because of randomness (sifted keys are only about 120 bits), but averaging many runs matches the 25% theory.
- A noisy but honest channel gives a small QBER, while a spy gives a large one. The 11% threshold separates the two.
- Bits compared in public must be thrown away, because Eve can see them.
- One shot per qubit is essential: real QKD sends each qubit once and cannot be copied.

## 9. Challenges and limitations
- The first run of matplotlib scans system fonts and can look frozen for a few minutes.
- A graph window left open blocks the terminal until it is closed.
- This is a simulation, not real quantum hardware, and it covers only the intercept-resend attack.
- Error correction and privacy amplification are not implemented, so the key is not distilled further.
- Classical authentication of the public channel is assumed, not simulated.

## 10. Future scope
- Run the circuits on real IBM Quantum hardware
- Add error correction and privacy amplification
- Simulate other attacks, such as photon-number splitting
- Compare with the E91 protocol

## 11. Acknowledgements
- Qiskit documentation and the Qiskit Textbook BB84 chapter
- Quantum Computing Internship Handbook (Project 14)
