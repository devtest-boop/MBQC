import os, tempfile
os.environ['MPLCONFIGDIR'] = tempfile.gettempdir()

from pymatching import Matching
import numpy as np

from circuit import Circuit
# import decode
import GUI

def X_logical_error(Hz, X_fix):
  if np.sum(X_fix) == 0: return False
  if np.sum(X_fix) > 0:
    for i in range(Hz.shape[0]):
      # if overlap is odd for one of the rows then not a logical error
      if np.sum(np.multiply(X_fix, Hz[i]))%2 != 0:
        return False
    # if overlap is even for all rows then logical error
    return True
  # if the fix op is all 0 then no logical error
  return False

def Z_logical_error(Hx, Z_fix):
  if np.sum(Z_fix) > 0:
    for i in range(Hx.shape[0]):
      # if overlap is odd for one of the rows then not a logical error
      if np.sum(np.multiply(Z_fix, Hx[i]))%2 != 0:
        return False
    # if overlap is even for all rows then logical error
    return True
  # if the fix op is all 0 then no logical error
  return False

def one_surface_code_please(noise=0.001, distance=5, rounds=7, shots=3):
  X_logical_errors = 0
  Z_logical_errors = 0
  for i in range(shots):
    print("shot", i)
    
    #run the rounds and gather outcomes
    circ = Circuit(noise=noise, distance=distance, rounds=rounds)
    GUI.draw_surface(circ)
    mx = Matching(circ.Hx)
    mz = Matching(circ.Hz)

    # analyze outcomes
    # print("outcomes", circ.outcomes)
    for j in range(circ.rounds):
      start = j * len(circ.X_qs + circ.Z_qs)
      end = (j+1) * len(circ.X_qs + circ.Z_qs)
      X_outcomes = circ.outcomes[start:start+len(circ.X_qs)]
      Z_outcomes = circ.outcomes[start+len(circ.X_qs):end]
      for _ in range(len(circ.X_qs)): circ.X_qs[_].outcome = X_outcomes[_]
      for _ in range(len(circ.Z_qs)): circ.Z_qs[_].outcome = Z_outcomes[_]
      # x_anyons = [q.pos for q in qs if q.type == "Xsyndrome" and q.outcome^q.prev_outcome]
      # z_anyons = [q.pos for q in qs if q.type == "Zsyndrome" and q.outcome^q.prev_outcome]
      x_anyons = np.array([1 if q.outcome^q.prev_outcome else 0 for q in circ.X_qs])
      z_anyons = np.array([1 if q.outcome^q.prev_outcome else 0 for q in circ.Z_qs])
      print(x_anyons.shape)
      print(circ.Hx.shape)
      # X_flags = [circ.X_qs[i].pos for i in range(len(circ.X_qs)) if x_anyons[i] == 1]
      # Z_flags = [circ.Z_qs[i].pos for i in range(len(circ.Z_qs)) if z_anyons[i] == 1]
      decoded_Z_errors_bits = mx.decode(x_anyons)
      decoded_X_errors_bits = mz.decode(z_anyons)
      # decoded_Z_errors_pos = [circ.data_qs[_].pos for _ in range(len(decoded_X_errors)) if decoded_X_errors[_] == 1]
      # decoded_X_errors_pos = [circ.data_qs[_].pos for _ in range(len(decoded_Z_errors)) if decoded_Z_errors[_] == 1]
      print("round", j)
      print("X outcomes:", X_outcomes)
      print("Z outcomes:", Z_outcomes)
      if j > 0:
        actual_X_errors_pos = circ.actual_X_errors[j-1]
        actual_Z_errors_pos = circ.actual_Z_errors[j-1]
        actual_X_errors_bits = np.array([1 if dq.pos in actual_X_errors_pos else 0 for dq in circ.data_qs])
        actual_Z_errors_bits = np.array([1 if dq.pos in actual_Z_errors_pos else 0 for dq in circ.data_qs])
        X_op_after_fix = actual_X_errors_bits^decoded_X_errors_bits
        Z_op_after_fix = actual_Z_errors_bits^decoded_Z_errors_bits
        # print("actual X errors:", actual_X_errors_pos)
        # print("actual Z errors:", actual_Z_errors_pos)
        print("actual Z errors: ", actual_Z_errors_bits)
        print("actual X errors: ", actual_X_errors_bits)
        # print("X flags", X_flags)
        # print("Z flags", Z_flags)
        print("decoded Z errors:", decoded_Z_errors_bits)
        print("decoded X errors:", decoded_X_errors_bits)
        # print("decoded X errors:", decoded_X_errors_pos)
        # print("decoded Z errors:", decoded_Z_errors_pos)
        print("Z op after fix:  ", Z_op_after_fix)
        print("X op after fix:  ", X_op_after_fix)
        if Z_logical_error(circ.Hx, Z_op_after_fix):
          print("Z logical error")
          Z_logical_errors += 1
        if X_logical_error(circ.Hz, X_op_after_fix):
          print("X logical error")
          X_logical_errors += 1
      # for q in circ.X_qs + circ.Z_qs: q.prev_outcome = q.outcome
      print()
    
    print()
  return [X_logical_errors/shots, Z_logical_errors/shots]