import stim
import numpy as np

import GlueCode
import Lattice


# Function from https://github.com/quantumlib/Stim/blob/main/doc/getting_started.ipynb
# def count_logical_errors(circuit: stim.Circuit, num_shots: int) -> int:
#     shots = circuit.compile_detector_sampler().sample(num_shots, append_observables=True)

#     detector_parts = shots[:, :circuit.num_detectors]
#     # print("detector_parts:", detector_parts)
#     actual_observable_parts = shots[:, circuit.num_detectors:]
#     # print("actual_observable_parts:", actual_observable_parts)
#     predicted_observable_parts = GlueCode.predict_observable_errors_using_pymatching(circuit, detector_parts)
#     print("predicted_observable_parts:", predicted_observable_parts)

#     num_errors = 0
#     for actual, predicted in zip(actual_observable_parts, predicted_observable_parts):
#         if not np.array_equal(actual, predicted):
#             num_errors += 1
#     return num_errors

def update_pauli_frame(pauli_frame, detector_output_round):
  new_gates = pair_anyons(detector_output_round)
  for i in range(len(pauli_frame)):
    pauli_frame[i] += new_gates[i]
  optimize_pauli_frame(pauli_frame)

def get_anyons(detector_output_round):
  # Assumes first half of detector output correponds to Z syndrome measurements
  anyons = []
  # 6 Z syndrome qubits and 6 X.
  # Get the positions of the syndrome qubits.
  # Position of the first Z syndrome qubit
  # The first row is Z.
  # The first column is X.
  for i in range(len(detector_output_round)):
    if detector_output_round[i] == 1:
      anyon = -1
      anyon.lattice_pos = qubit.lattice_pos
      anyon.type = "Z" if i < len(detector_output_round)/2 else "X"
      anyons += anyon
  return anyons

def pair_anyons(lattice, anyon1, anyon2):
  # Call this function on every round of detector outputs.
  # returns an array of arrays, containing gates to be applied on each data qubit
  if anyon1.type != anyon2.type:
    return -1
  gate_type = anyon1.type
  # Compute a list a of data qubit positions
  # representing a path that connects the two anyons.
  return pairing

def optimize_pauli_frame(pauli_frame):
  # Cancels out adjacent X's or Z's applied on a given qubit.
  for i in range(len(pauli_frame)):
    if i < len(pauli_frame) - 1:
      if pauli_frame[i] == pauli_frame[i+1]:
        del pauli_frame[i]
        del pauli_frame[i+1]

# actual_errors comes from the Lattice object we are dealing with.

def happened_logical_error(final_pauli_frame, actual_errors):
  # The final pauli frame ideally fixes the actual errors when applied.
  # But sometimes it makes a mistake and leads to a logical gate being applied by accident.
  # A logical X gate is when X's are applied between the two X boundaries of the surface.
  # A logical Z gate is applied when Z's are applied between the two Z boundaries.

  # We choose the Z boundaries to be top and bottom boundaries.
  def exists_entire_row_of_data_qubits_with_X_applied_on_them(combined_frame):
    number_of_rows = Lattice.length
    number_of_columns = Lattice.width
    for j in range(number_of_rows):
      row = combined_frame[number_of_columns*j:number_of_columns*(j+1)]
      for qubit_gates in row:
        if "X" not in qubit_gates:
          flag = 1
      if flag == 0: return True
    return False
  
  def exists_entire_column_of_data_qubits_with_Z_applied_on_them(combined_frame):
    for column_of_data_qubits in columns:
      for qubit_gates in column_of_data_qubits:
        if "Z" not in qubit_gates:
          flag = 1
        if flag == 0: return True
    return False

  diagonal_cases = False
  
  happened_X_logical_error = exists_entire_row_of_data_qubits_with_X_applied_on_them() or diagonal_cases
  happened_Z_logical_error = exists_entire_column_of_data_qubits_with_Z_applied_on_them()
  
  return happened_X_logical_error or happened_Z_logical_error

def count_logical_errors2(Circuit):
  # Count logical errors at the end of each shot
  # shots
  # each shot creates the circuit and its lattice from scratch so we get a different distribution of error gates.
  # final_pauli_frame, 
  actual_errors = Circuit.Lattice.actual_errors
  num_errors = 0
  # structure of Pauli frame:
  # A list of operators to be applied in order
  # on the data qubits. Or equivalently
  # to interpret the measurement outcomes.
  # Array of arrays one for each data qubit.
  pauli_frame = [[] for i in range(len(Circuit.data_qubits))]

  if happened_logical_error(final_pauli_frame, actual_errors):
    num_errors += 1
  return num_errors

# def print_samples_from_circuit(circuit: Circuit.Circuit, shots):
#   samples = circuit.circuit.compile_sampler().sample(shots=shots)
#   # print("samples", samples)
#   for i in range(shots):
#     print("shot " + str(i))
#     shot = samples[i]
#     for j in range(circuit.code_rounds):
#       print("round " + str(j) + ":", shot[len(circuit.syndrome_qubits)*j:len(circuit.syndrome_qubits)*(j+1)])
#     print("\n")

# def create_surface_stabilize_and_print_detector_outputs(noise=0.001, code_distance=5, code_rounds=7, shots=3):
#   surface_already_drawn = False
#   for i in range(shots):
#     print("shot " + str(i))
#     circ = Circuit.Circuit(noise=noise, distance=code_distance, code_rounds=code_rounds)
#     if not surface_already_drawn:
#       GUI.draw_surface(circ)
#       surface_already_drawn = True
#     samples = circ.circuit.compile_detector_sampler().sample(shots=1) # we do the shots in a loop like this because we insert X errors manually
#     shot = samples[0]
#     for j in range(circ.code_rounds):
#       print("round " + str(j) + ":", shot[len(circ.syndrome_qubits)*j:len(circ.syndrome_qubits)*(j+1)])
#     print()

# def print_detector_samples_from_circuit_old(circuit: Circuit.Circuit, shots):
#   detector_samples = circuit.circuit.compile_detector_sampler().sample(shots=shots)
#   # print("detector samples", detector_samples)
#   for i in range(shots):
#     print("shot " + str(i))
#     shot = detector_samples[i]
#     for j in range(circuit.code_rounds-1):
#       round = shot[len(circuit.syndrome_qubits)*j:len(circuit.syndrome_qubits)*(j+1)]
#       print("Between rounds " + str(j) + " and " + str(j+1) + ":", GUI.emojify(round))
#     print("\n")

# def print_detector_samples_from_circuit(circuit: Circuit.Circuit, shots):
#   samples = circuit.circuit.compile_sampler().sample(shots=shots)
#   # print("detector samples", detector_samples)
#   for i in range(shots):
#     print("shot " + str(i))
#     shot = samples[i]
#     for j in range(circuit.code_rounds-1):
#       this_round = shot[len(circuit.syndrome_qubits)*j:len(circuit.syndrome_qubits)*(j+1)]
#       next_round = shot[len(circuit.syndrome_qubits)*(j+1):len(circuit.syndrome_qubits)*(j+2)]
#       flipped_syndromes = [x^y for (x,y) in zip(this_round,next_round)]
#       print("round " + str(j) + " xor round " + str(j+1) + ":", flipped_syndromes)
#     print("\n")

# Function from https://github.com/quantumlib/Stim/blob/main/doc/getting_started.ipynb
# def plot_error_threshold():
#   num_shots = 1000
#   for d in [3, 5, 7]:
#       xs = []
#       ys = []
#       for noise in [0.1, 0.2, 0.3, 0.4, 0.5]:
#           circuit = Circuit.Circuit(noise, d)
#           xs.append(noise)
#           ys.append(CountLogicalErrors.count_logical_errors(circuit.circuit, num_shots) / num_shots)
#       plt.plot(xs, ys, label="d=" + str(d))
#   plt.semilogy()
#   plt.xlabel("physical error rate")
#   plt.ylabel("logical error rate")
#   plt.legend()
#   plt.show()

# def plot_error_threshold2():
#   num_shots = 1000
#   for d in [3, 5, 7]:
#       xs = []
#       ys = []
#       for noise in [0.1, 0.2, 0.3, 0.4, 0.5]:
#           # If you create the circuit again in each shot then we get a different distribution of data qubit errors.
#           circuit = Circuit.Circuit(noise, d)
#           xs.append(noise)
#           ys.append(CountLogicalErrors.count_logical_errors(circuit.circuit, num_shots) / num_shots)
#       plt.plot(xs, ys, label="d=" + str(d))
#   plt.semilogy()
#   plt.xlabel("physical error rate")
#   plt.ylabel("logical error rate")
#   plt.legend()
#   plt.show()

# Print.plot_error_threshold()
# Print.print_samples_from_circuit(circ, shots=3)
# Print.print_detector_samples_from_circuit(circ, shots=3)
# Print.create_surface_stabilize_and_print_detector_outputs()

# Print.create_surface_stabilize_and_print_syndrome_measurements(noise=0.05, code_distance=3, code_rounds=7, shots=5)


# Add detector for each syndrome qubit measurement
# if i > 0:
#   for j in range(len(self.syndrome_qubits)):
#     self.lattice.add_detector(index1=-2*len(self.syndrome_qubits)+j, index2=-len(self.syndrome_qubits)+j)

# print("Circuit:", self.lattice.circuit_string)

# def add_detector(self, index1, index2):
#   # Detects parity of measurement outcomes
#   self.circuit_string += "DETECTOR" + " " + "rec[" + str(index1) + "]" + " " + "rec[" + str(index2) + "]" + "\n"

# def add_observable_include(self):
#   self.circuit_string += "OBSERVABLE_INCLUDE(0)" + " rec[-1]" + "\n"