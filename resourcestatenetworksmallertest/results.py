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
        # X_errors = circ.actual_X_errors
        # Z_errors = circ.actual_Z_errors
        # print("actual X errors", X_errors)
        # print("actual Z errors", Z_errors)

        decoded_error_vector = m.decode(circ.syndrome)
        print("decoded error vector", decoded_error_vector)

        if 0:
          logical_errors += 1

    return logical_errors/shots