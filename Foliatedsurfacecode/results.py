import os, tempfile
os.environ['MPLCONFIGDIR'] = tempfile.gettempdir()

from circuit import Circuit
import decode

def create_surface_stabilize_and_print_syndrome_measurements(noise=0.001, code_distance=5, code_rounds=8, shots=3):
  X_logical_errors = 0
  Z_logical_errors = 0
  for i in range(shots):
    circ = Circuit(noise=noise, distance=code_distance, layers=code_rounds)
    circ.measure_all()
    print("shot", i)
    # print("outcomes", [q.outcome for q in circ.lattice.qubits])
    X_logical_error = False
    Z_logical_error = False

    lat = circ.lattice
    for j in range(circ.layers):
      if j > 0:
        print("layer", j)
        actual_X_errors = [q.lattice_pos for q in lat.qubits if q.lattice_pos[2] == j and q.X_error]
        print("actual X errors", actual_X_errors)
        actual_Z_errors = [q.lattice_pos for q in lat.qubits if q.lattice_pos[2] == j and q.Z_error]
        print("actual Z errors", actual_Z_errors)

        anyons = []
        # consider a q in the lattice
        for q in lat.qubits:
          # if q is a syndrome qubit
          if q.type == "Xsyndrome" or q.type == "Zsyndrome":
            # in this layer
            if q.lattice_pos[2] == j:
              pos = q.lattice_pos
              # get the positions in the neighborhood of q in this layer
              positions = lat.neighbourhood(pos)
              # get the positions in the directly below
              positions_below = [[p[0],p[1],p[2]-1] for p in positions]
              # get the data qubits at these positions (there should be at most 4)
              data_qubits_below = [lat.get_qubit_by_pos(p) for p in positions_below]
              # get the outcomes at these positions
              outcomes_below = [d.outcome for d in data_qubits_below]
              # get the parity of the outcomes (True means odd parity)
              parity = True if sum(outcomes_below) % 2 == 1 else False
              # get the syndrome qubit in the second layer down
              # get the syndrome outcome from the second layer down
              if j > 1:
                prev_syndrome_qubit = lat.get_qubit_by_pos(pos[0],pos[1],pos[2]-2)
                # iff the parity is odd then interpret the syndrome outcome in the current layer as flipped
                adjusted_outcome = not prev_syndrome_qubit.outcome if parity else prev_syndrome_qubit.outcome
                if adjusted_outcome ^ q.outcome:
                  anyons.append(q)

        print("anyons", anyons)

        # if len(anyons) % 2 == 1:
        #   for i in range(len(anyons)):
        #     if anyons[i][0] == circ.lattice.w-1 or anyons[i][0] == 0:
        #       if anyons[i][1] == circ.lattice.h-2 or anyons[i][1] == 1:
        #         edge_anyon = anyons[i]
        #         del(anyons[i])
        #         break

        # placeholder pairing
        anyon_pairs = [ [anyons[i].lattice_pos, anyons[i+1].lattice_pos] for i in range(len(anyons)-1)]
        print(anyon_pairs)

        paths = decode.pairs_to_paths(anyon_pairs)
        print(paths)
      #   if len(edge_anyon) > 0:
      #     paths += [decode.path_to_edge_x(circ, edge_anyon)]
    
      #   if decode.X_logical_error(circ, x_paths, circ.actual_X_errors[j-1]): X_logical_error = True
      #   if decode.Z_logical_error(circ, z_paths, circ.actual_Z_errors[j-1]): Z_logical_error = True

      print()
    if X_logical_error: X_logical_errors += 1
    if Z_logical_error: Z_logical_errors += 1

  print()
  print("logical X error rate", X_logical_errors/shots)
  print("logical Z error rate", Z_logical_errors/shots)
  return X_logical_errors/shots, Z_logical_errors/shots