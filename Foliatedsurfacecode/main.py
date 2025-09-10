import results
import matplotlib.pyplot as plt

sizes = [3,5,7] # size of a layer?
shots = 50
rounds = 7 # how many layers?
noises = [0.01, 0.04, 0.06, 0.08, 0.1, 0.12, 0.14, 0.16]
X_logical_errors = []
Z_logical_errors = []

# Print.plot_error_threshold()
# Print.print_samples_from_circuit(circ, shots=3)
# Print.print_detector_samples_from_circuit(circ, shots=3)
# Print.create_surface_stabilize_and_print_detector_outputs()

# Print.create_surface_stabilize_and_print_syndrome_measurements(noise=0.05, code_distance=3, code_rounds=7, shots=5)

for size in sizes:
  X_logical_errors.append([])
  Z_logical_errors.append([])
  for noise in noises:
    logical_error_rates = results.create_surface_stabilize_and_print_syndrome_measurements(noise=noise, code_distance=size, code_rounds=rounds, shots=shots)
    print(logical_error_rates)
    X_logical_error_rate = logical_error_rates[0]
    Z_logical_error_rate = logical_error_rates[1]
    # append X logical error rate to list
    X_logical_errors[-1].append(X_logical_error_rate)
    # append Z logical error rate to list
    Z_logical_errors[-1].append(Z_logical_error_rate)

# a curve for each surface size
for i in range(len(sizes)):
  plt.plot(noises, X_logical_errors[i])
plt.xlabel("noise prob.")
plt.ylabel("rate of logical X error")
plt.show()