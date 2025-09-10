from pymatching import Matching
import numpy as np

# follows this tutorial https://pymatching.readthedocs.io/en/stable/usage.html#Getting-Started

Hz = np.array([
    [1,1,0,0,0],
    [0,1,1,0,0],
    [0,0,1,1,0],
    [0,0,0,1,1]
])
print("parity check matrix:", Hz, "\n")

m = Matching(Hz)

noise_actual = np.array([0,0,1,1,0])
print("noise_actual:", noise_actual, "\n")


syndrome = Hz@noise_actual % 2
print("syndrome:", syndrome, "\n")

noise_decoded = m.decode(syndrome)
print("noise_decoded", noise_decoded, "\n")