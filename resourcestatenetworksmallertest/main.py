from results import one_small_network_please
import matplotlib.pyplot as plt

shots = 50
noises = [0.01, 0.04, 0.06, 0.08, 0.1, 0.12, 0.14, 0.16]
# noises = [0.1]
logical_error_rates = []

for noise in noises:
  logical_error_rate = one_small_network_please(noise=noise, shots=shots)
  print(logical_error_rate)
  logical_error_rates.append(logical_error_rate)

plt.plot(noises, logical_error_rates)
plt.xlabel("noise prob.")
plt.ylabel("rate of logical errors")
plt.show()