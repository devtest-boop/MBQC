from results import one_surface_code_please
import matplotlib.pyplot as plt

distances = [3, 4, 5]
shots = 50
rounds = 7
# noises = [0.01, 0.04, 0.06, 0.08, 0.1, 0.12, 0.14, 0.16]
noises = [0.01, 0.02, 0.03, 0.04, 0.05]
X_logical_error_rates = []
Z_logical_error_rates = []

for d in distances:
  X_logical_error_rates.append([])
  Z_logical_error_rates.append([])
  for noise in noises:
    logical_error_rates = one_surface_code_please(noise=noise, distance=d, rounds=rounds, shots=shots)
    print(logical_error_rates)
    X_logical_error_rates[-1].append(logical_error_rates[0])
    Z_logical_error_rates[-1].append(logical_error_rates[1])

# a curve for each surface size
for i in range(len(distances)):
  plt.plot(noises, X_logical_error_rates[i])
plt.xlabel("noise prob.")
plt.ylabel("rate of logical X error")
plt.show()