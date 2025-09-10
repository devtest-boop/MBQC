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
    self.check1 = -1 # X₂X₅  ^ Z₆Z₉ ^ X₁₀X₁₄ ^ Z₄Z₁₃
    self.check2 = -1 # Z₄Z₁₃ ^ X₃X₇ ^ Z₈Z₁₁  ^ X₁₂X₁₅
    #
    #        0   1           3   4
    #
    #            ₆           ₉        
    #  0         O           O          
    #            |           |       
    #  1       ₅ O           O ₁₀       
    #
    #  2       ₂ O           O ₁₄       
    #            |           |       
    #  3   ₁ O---O ₄      ₁₃ O---O ₁₆   
    #            |           |       
    #  4       ₃ O           O ₁₅       

    #  5       ₇ O           O ₁₂       
    #            |           |       
    #  6         O           O          
    #            ₈           ₁₁    
    #
    #                 Z₆Z₉
    #                  |
    #            X₂X₅--.--X₁₀X₁₄
    #                  |
    #                 Z₄Z₁₃
    #                  |
    #            X₃X₇--.--X₁₂X₁₅
    #                  |
    #                 Z₈Z₁₁
    #
    # we design the circuit with specified check operators.
    # we initialize the check matrix with the check operators.
    # first row is the top check
    # entries are X₂X₅, Z₆Z₉, X₁₀X₁₄, Z₄Z₁₃, X₃X₇, Z₈Z₁₁, X₁₂X₁₅
    self.check_matrix = np.array([[1, 1, 1, 1, 0, 0, 0],
                                  [0, 0, 0, 1, 1, 1, 1]])
    self.syndrome = -1
    
    self.make_graph_states()
    self.make_noise()
    self.measure()

  def make_stim_circuit(self):
    self.stim_circuit = stim.Circuit(self.lattice.circuit_string)

  def two_qubit_graph_state(self, pos1, pos2):
    lat = self.lattice
    lat.add_H_by_pos(pos1)
    lat.add_H_by_pos(pos2)
    lat.add_CZ_by_pos(pos1, pos2)
  
  def make_graph_states(self):
    # two qubit graph states
    pairs = [[0,1], [1,1],
             [0,3], [1,3],
             [6,1], [5,1],
             [6,3], [5,3]]
    for i in range(0,len(pairs),2):
      self.two_qubit_graph_state(pairs[i], pairs[i+1])
    
    lat = self.lattice
    #make the 4-qubit graph states
    lat.add_H_by_pos([3,0])
    lat.add_H_by_pos([2,1])
    lat.add_H_by_pos([3,1])
    lat.add_H_by_pos([4,1])
    lat.add_CZ_by_pos([3,1],[3,0])
    lat.add_CZ_by_pos([3,1],[2,1])
    lat.add_CZ_by_pos([3,1],[4,1])

    lat.add_H_by_pos([3,4])
    lat.add_H_by_pos([2,3])
    lat.add_H_by_pos([3,3])
    lat.add_H_by_pos([4,3])
    lat.add_CZ_by_pos([3,3],[3,4])
    lat.add_CZ_by_pos([3,3],[2,3])
    lat.add_CZ_by_pos([3,3],[4,3])

  def make_noise(self):
    lat = self.lattice
    for q in lat.qubits:
      if lat.add_X_error(self.noise, q):
        self.actual_X_errors.append(q.pos)
      if lat.add_Z_error(self.noise, q):
        self.actual_Z_errors.append(q.pos)

  def measure(self):
    lat = self.lattice
    pairs = [[2,1], [1,1],
             [0,1], [0,3],
             [1,3], [2,3],
             [3,1], [3,3],
             [4,1], [5,1],
             [6,1], [6,3],
             [4,3], [5,3]]
    for i in range(0,len(pairs),2):
      lat.add_Bell_measurement_by_pos(pairs[i], pairs[i+1])
    for pos in pairs:
      lat.add_MR(lat.get_qubit_by_pos(pos))
    # run circuit and gather outcomes
    self.make_stim_circuit()
    self.outcomes = self.stim_circuit.compile_sampler().sample(shots=1)[0]
    print("outcomes:", self.outcomes)
    # assign outcomes to the qubits
    for i in range(len(pairs)):
      lat.get_qubit_by_pos(pairs[i]).outcome = self.outcomes[i]
    # X₂X₅  ^ Z₆Z₉ ^ X₁₀X₁₄ ^ Z₄Z₁₃
    self.check1 = (lat.get_qubit_by_pos([2,1]).outcome ^
             lat.get_qubit_by_pos([0,3]).outcome ^
             lat.get_qubit_by_pos([1,3]).outcome ^
             lat.get_qubit_by_pos([3,3]).outcome)
    # Z₄Z₁₃ ^ X₃X₇ ^ Z₈Z₁₁  ^ X₁₂X₁₅
    self.check2 = (lat.get_qubit_by_pos([3,3]).outcome ^
             lat.get_qubit_by_pos([4,1]).outcome ^
             lat.get_qubit_by_pos([6,3]).outcome ^
             lat.get_qubit_by_pos([4,3]).outcome)
    print("checks:", [self.check1, self.check2])
    self.syndrome = np.array([self.check1, self.check2])