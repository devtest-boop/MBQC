import circuit

# If there are N blocks
# how many checks should there be?
# 2 checks per block. So 2N.
# For 8 blocks there should be 16 checks.
def compute_checks_old(network):
  primal_checks = []
  dual_checks = []
  for b in network.blocks:
    primal_flag = False
    dual_flag = False
    for q in b.get_block_qubits():
      if q.is_center_qubit:
        # an ideal 4-star resource state
        # |++++> is already a +1 eigenstate of XXXX.
        # has outcome 0 on the center qubit. Then it is a +1 eigenstate of ZZZZ.
        # If the outcome is 1
        # then the resulting state is -1 eigenstate of ZZZZ; Equivalently, a +1 eigenstate of -ZZZZ.
        # It is still a +1 eigenstate of XXXX because XXXX and -ZZZZ commute;
        # Errors that flip ZZZZ +1 states to -1 states: odd parity X errors; 
        # So model outcome 1 as ideal state with X error? On one of the "arm" qubits; Does it matter which arm qubit we choose?
        # Append to list of applied errors? No. List reserved for errors applied in the simulation to test.
        ...
      # Outcome on arm qubits can be 0 or 1.
      # 1 means -ve eigenstate observed
      # If a node ends up True then it has been flipped
      else:
        # The outcomes on the arm qubits
        # correspond to the Bell measurement group observables;
        # If the measurement operators were XX and ZZ then
        # Then one of the measurements is the outcome of XX
        # and the other is the outcome of ZZ; Which is which?
        # Edge qubits and face qubits;
        # Primal syndrome check and dual syndrome check;
        if q in b.get_face_qubits():
          if q.outcome == 1:
            primal_flag = not primal_flag
        elif q in b.get_edge_qubits():
            dual_flag = not dual_flag
    # put result in checks[i]
    primal_checks.append(primal_flag)
    dual_checks.append(dual_flag)
  return [primal_checks, dual_checks]

def draw_primal_syndrome_graph(network):
  for block in network.blocks:
    block.compute_checks()
    ...
  return graph

def draw_dual_syndrome_graph(network):
  for block in network.blocks:
    block.compute_checks()
    ...
  return graph

def decode(network):
  guessed_errors = []

  ...

  # return guessed_errors 
  # in the same format as Pauli_errors_actual

  # guessed_errors = [{"type":"X", "pos":q.lattice_pos} for q in network.lattice.qubits]
  
  return guessed_errors

def count_logical_errors(network : circuit.Circuit):
  # outcomes is a list of outcomes from all the shots.
  # so outcomes[0] would be all the outcomes from the first shot.
  # print("outcomes[0]", outcomes[0][0])
  # Need outcomes in list form

  for b in network.blocks:
    b.compute_checks()
  
  # primal_checks = [b.primal_check for b in network.blocks]
  dual_checks = [b.dual_check for b in network.blocks]

  actual_primal_checks = [b.compute_checks_from_applied_gates()[0] for b in network.blocks]
  actual_dual_checks = [b.compute_checks_from_applied_gates()[1] for b in network.blocks]
  
  # print("primal_checks:       ", primal_checks)
  print("actual_primal_checks:", actual_primal_checks)
  print("dual_checks:         ", dual_checks)
  print("actual_dual_checks:  ", actual_dual_checks)

  # for b in network.blocks:
  #   dual_check = b.compute_checks()[1]
  #   print(dual_check)
  

  # for b in network.blocks:
  #   for c in b.clusters:
  #     for q in c.qubits:
  #       if not q.is_center_qubit:
  #         print(q.outcome)
  
  count = 5
  # if flag_logical_error(network, outcomes):
  #   count += 1;
  return count

def flag_logical_error(network : circuit.Circuit, outcomes):
  # Compare stabilizer signs, guessed and actual;
  guessed_signs = decode.decode(network, outcomes);
  # actual_signs = network.Pauli_errors_actual;

  # Compare guessed errors with actual errors
  # to see if you correctly identify the error
  # and can fix it, in which case no logical error.
  if actual_signs != guessed_signs:
    return True

  return False