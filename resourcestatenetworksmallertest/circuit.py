import stim
import numpy as np

from lattice import Lattice

class Circuit:
  def __init__(self, noise):
    self.lattice = Lattice()
    self.stim_circuit = -1
    self.noise = noise
    self.actual_X_errors = []
    self.actual_Z_errors = []
    self.outcomes = -1
    self.check1 = -1 # X₃X₆Z₂Z₇
    self.check2 = -1 # Z₂Z₇X₄X₈
    #
    #             ₃       ₆      
    #             o       o      
    #             |       |      
    #       ₁ o---o₂     ₇o---o ₅
    #             |       |      
    #             o       o      
    #             ₄       ₈      
    #
    #
    #                X₃X₆
    #                  |
    #                  .
    #                  |
    #                 Z₂Z₇
    #                  |
    #                  .
    #                  |
    #                 X₄X₈
    #
    # we design the circuit with specified check operators.
    # we initialize the check matrix with the check operators.
    # first row is the top check
    # entries are X₃X₆, Z₂Z₇, X₄X₈
    self.check_matrix = np.array([[1, 1, 0],
                                  [0, 1, 1]])
    self.syndrome = -1
    
    self.make()

  def make_stim_circuit(self):
    self.stim_circuit = stim.Circuit(self.lattice.circuit_string)

  def make(self):    
    lat = self.lattice

    # make resource states
    # left
    q1 = lat.create_qubit_at_pos(0,1)
    q2 = lat.create_qubit_at_pos(1,1)
    q3 = lat.create_qubit_at_pos(1,2)
    q4 = lat.create_qubit_at_pos(1,0)
    lat.add_H(q1); lat.add_H(q2); lat.add_H(q3); lat.add_H(q4)
    lat.add_CZ(q1,q2); lat.add_CZ(q2,q3); lat.add_CZ(q2,q4)
    #right
    q5 = lat.create_qubit_at_pos(3,1)
    q7 = lat.create_qubit_at_pos(2,1)
    q6 = lat.create_qubit_at_pos(2,2)
    q8 = lat.create_qubit_at_pos(2,0)
    lat.add_H(q5); lat.add_H(q7); lat.add_H(q6); lat.add_H(q8)
    lat.add_CZ(q5,q7); lat.add_CZ(q7,q6); lat.add_CZ(q7,q8)

    # make noise
    for q in lat.qubits:
      if lat.add_X_error(self.noise, q):
        self.actual_X_errors.append(q.pos)
      if lat.add_Z_error(self.noise, q):
        self.actual_Z_errors.append(q.pos)
    
    # measure
    lat.add_Bell_measurement(q3, q6)
    lat.add_Bell_measurement(q2, q7)
    lat.add_Bell_measurement(q4, q8)
    lat.add_MR(q3); lat.add_MR(q6)
    lat.add_MR(q2); lat.add_MR(q7)
    lat.add_MR(q4); lat.add_MR(q8)
    # run circuit and gather outcomes
    self.make_stim_circuit()
    self.outcomes = self.stim_circuit.compile_sampler().sample(shots=1)[0]
    print("outcomes:", self.outcomes)
    # assign outcomes to the qubits
    q3.outcome = self.outcomes[0]
    q6.outcome = self.outcomes[1]
    q2.outcome = self.outcomes[2]
    q7.outcome = self.outcomes[3]
    q4.outcome = self.outcomes[4]
    q8.outcome = self.outcomes[5]

    X3X6_out = q3.outcome
    Z2Z7_out = q7.outcome
    X4X8_out = q4.outcome

    # assemble syndrome vector from outcomes
    self.syndrome = np.array([X3X6_out, Z2Z7_out, X4X8_out])