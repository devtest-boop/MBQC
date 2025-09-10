import matplotlib.pyplot as plt
import circuit
import decode
import four_star_network

def print_samples_from_circuit(c: circuit.Circuit, shots):
  samples = c.stim_circuit.compile_sampler().sample(shots=shots)
  
  print("Created qubits:", c.lattice.stim_id_counter, "\n")

  print("Obtained measurement outcomes:", str(len(samples[0])), "\n")

  print("The outer qubits should remain unmeasured. How many?", -1, "\n")

  # file = open('outcomes.txt', 'w')

  for i in range(shots):
    print("shot " + str(i))
    shot = samples[i]
    print(shot)

    # file.write("shot " + str(i) + "\n")

    # file.write(''.join(str(s) for s in shot))
    # file.write('\n')
  
  # file.close()

def plot_error_threshold():
  plt.figure()
  num_shots = 3
  
  noise_values = [0.1, 0.3]
  layer_sizes = [2,3]
  layers = [1,2]

  # Compute a single entry for each s, l, n config
  logical_error_rates = []
  
  for s in layer_sizes:
    for l in layers:
      for n in noise_values:
        print("noise:", n, "layers:", l, "layer_size:", s)
        # In each shot
        for _ in range(num_shots):
          # Create a network and measure all the qubits
          network = four_star_network.FourStarNetwork(noise=n, layer_size=s, layers=l)
          network.four_star_foliated_surface_code()
          network.measure_all()
        rate = decode.count_logical_errors(network) / num_shots
        logical_error_rates.append({"parameters":[s,l,n], "rate":rate})

  for n in noise_values:
    print("noise value:", n)
    for l in layers:
      print("  layers:", l)
      tmp = []
      for s in layer_sizes:
        print("    layer size:", s)
        for rate in logical_error_rates:
          if rate["parameters"][2] == n:
            if rate["parameters"][1] == l:
              if rate["parameters"][0] == s:
                print("      rate:", rate["rate"])
  
  # plt.plot(noise_values, logical_error_rates)
  # plt.plot([i for i in range(5)], [j for j in range(5)])
  # plt.xlabel("physical error rate")
  # plt.ylabel("logical error rate")
  # plt.legend()
  # plt.savefig("threshold_plot.png")
  # plt.show()


# def draw_circuit(c : circuit.Circuit):
#   fig = plt.figure()
#   ax = fig.add_subplot(projection='3d')

#   qubits = c.lattice.qubits
  
#   xs = [q.lattice_pos[0] for q in qubits]
#   ys = [q.lattice_pos[1] for q in qubits]
#   zs = [q.lattice_pos[2] for q in qubits]
  
#   ax.scatter(xs, ys, zs, marker='o')

#   ax.set_xlabel('x')
#   ax.set_ylabel('y')
#   ax.set_zlabel('z')
  
#   plt.savefig("network.png")
#   # plt.show()