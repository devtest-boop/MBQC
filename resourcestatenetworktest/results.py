import os, tempfile

os.environ['MPLCONFIGDIR'] = tempfile.gettempdir()

from pymatching import Matching
import numpy as np

from circuit import Circuit

def one_small_network_please(noise=0.001, shots=3):
    logical_errors = 0
    for i in range(shots):
        print("shot", i)

        #run the rounds and gather outcomes
        circ = Circuit(noise=noise)
        m = Matching(circ.check_matrix)
        X_errors = circ.actual_X_errors
        Z_errors = circ.actual_Z_errors
        print("actual X errors", X_errors)
        print("actual Z errors", Z_errors)
        error_vector = np.array([0, 0, 0, 0, 0, 0, 0])
        # does the error vector correspond to the errors?
        q2pos  = [2,1]
        q5pos  = [1,1]
        q6pos  = [0,1]
        q9pos  = [0,3]
        q10pos = [1,3]
        q14pos = [2,3]
        q4pos  = [3,1]
        q13pos = [3,3]
        q3pos  = [4,1]
        q7pos  = [5,1]
        q8pos  = [6,1]
        q11pos = [6,3]
        q12pos = [5,3]
        q15pos = [4,3]
        error_vector[0] = int((q2pos in Z_errors)^(q5pos in Z_errors))
        error_vector[1] = int((q6pos in X_errors)^(q9pos in X_errors))
        error_vector[2] = int((q10pos in Z_errors)^(q14pos in Z_errors))
        error_vector[3] = int((q4pos in X_errors)^(q13pos in X_errors))
        error_vector[4] = int((q3pos in Z_errors)^(q7pos in Z_errors))
        error_vector[5] = int((q8pos in X_errors)^(q11pos in X_errors))
        error_vector[6] = int((q12pos in Z_errors)^(q15pos in Z_errors))
        print("error vector:", error_vector)
      
        decoded_error_vector = m.decode(circ.syndrome)
        print("decoded error vector", decoded_error_vector)

        fix = error_vector ^ decoded_error_vector
        print("op after fix:  ", fix)

        check1_after_fix = circ.check1 ^ fix[0] ^ fix[1] ^ fix[2] ^ fix[3]
        check2_after_fix = circ.check2 ^ fix[3] ^ fix[4] ^ fix[5] ^ fix[6]
        print("checks after fix:", [check1_after_fix, check2_after_fix])

        if check1_after_fix == 1 or check2_after_fix == 1:
          logical_errors += 1

    return logical_errors/shots
