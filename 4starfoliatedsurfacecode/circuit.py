import random, stim

from qubit import Qubit
from lattice import Lattice
# import GUI

class Circuit:
  def __init__(self, noise, layer_size, layers):
    self.noise = 0.0 # prob of error
    self.distance = 10 # remove this eventually
    self.layer_size = layer_size
    self.layers = layers
    self.circuit_string = ""
    self.stim_circuit = -1
    self.lattice = Lattice(self.layer_size * 3, self.distance+2, layers*9)

  def make_stim_circuit(self):
    self.stim_circuit = stim.Circuit(self.circuit_string)

  def measure_all(self):
    qs = self.lattice.qubits
    for q in qs: self.add_MR(q)
    self.make_stim_circuit()
    outcomes = self.stim_circuit.compile_sampler().sample(shots=1)[0]
    for i in range(len(qs)): qs[i].outcome = outcomes[i]
    return outcomes
  
  def add_H(self, q: Qubit):
    self.circuit_string += "H" + " " + str(q.stim_id) + "\n"

  def add_MR(self, q: Qubit):
    self.circuit_string += "MR" + " " + str(q.stim_id) + "\n" 

  def add_CZ(self, q1: Qubit, q2: Qubit):
    self.circuit_string += "CZ" + " " + str(q1.stim_id)+ " " + str(q2.stim_id) + "\n"

  def add_CX(self, q1: Qubit, q2: Qubit):
    self.circuit_string += "CX" + " " + str(q1.stim_id)+ " " + str(q2.stim_id) + "\n"

  def add_X_error(self, prob, q: Qubit):
    if random.random() < prob:
      self.circuit_string += "X" + " " + str(q.stim_id) + "\n"
      q.applied_gates.append("X")
  
  def add_Z_error(self, prob, q: Qubit):
    if random.random() < prob:
      self.circuit_string += "Z" + " " + str(q.stim_id) + "\n"
      q.applied_gates.append("Z")

  def add_prob_Bell_measurement(self, prob, q1: Qubit, q2: Qubit):
    # Aka fusion gate
    # With prob. p perform a Bell measurement
    # and otherwise measure in computational basis.
    if random.random() < prob:
        self.add_CX(q1, q2)
        self.add_H(q1)
    # self.add_MR(q1)
    # self.add_MR(q2)
    # We measure everything at once later;

  def add_X_error_by_pos(self, prob, pos):
    self.add_X_error(prob, self.lattice.get_qubit_by_pos(pos))

  def add_MR_by_pos(self, pos):
    self.add_MR(self.lattice.get_qubit_by_pos(pos))

  def add_CZ_by_pos(self, pos1, pos2):
    self.add_CZ(self.lattice.get_qubit_by_pos(pos1), self.get_qubit_by_pos(pos2))

  def add_CX_by_pos(self, pos1, pos2):
    if pos1 != False and pos2 != False:
      self.add_CX(self.lattice.get_qubit_by_pos(pos1), self.get_qubit_by_pos(pos2))