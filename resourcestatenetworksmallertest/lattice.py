import random
from qubit import Qubit

class Lattice:
  def __init__(self):
    self.qubits = []
    self.stim_id_counter = 0
    self.circuit_string = ""

  def create_qubit_at_pos(self, pos):
    if not pos: return False
    for q in self.qubits:
      if pos == q.pos: return False
    new_q = Qubit(self.stim_id_counter, pos)
    self.qubits.append(new_q)
    self.stim_id_counter += 1
    return new_q

  def get_qubit_by_pos(self, pos):
    for q in self.qubits:
      if q.pos == pos:
        return q
    return False

  def add_X_error(self, prob, Q: Qubit):
    if random.random() < prob:
      self.circuit_string += "X" + " " + str(Q.stim_id) + "\n"
      return True
    return False
  
  def add_Z_error(self, prob, Q: Qubit):
    if random.random() < prob:
      self.circuit_string += "Z" + " " + str(Q.stim_id) + "\n"
      return True
    return False

  def add_H(self, Q: Qubit):
    self.circuit_string += "H" + " " + str(Q.stim_id) + "\n"

  def add_MR(self, Q: Qubit):
    self.circuit_string += "MR" + " " + str(Q.stim_id) + "\n" 

  def add_CZ(self, Q1: Qubit, Q2: Qubit):
    if Q1 == False or Q2 == False: return False
    self.circuit_string += "CZ" + " " + str(Q1.stim_id) + " " + str(Q2.stim_id) + "\n"

  def add_CX(self, Q1: Qubit, Q2: Qubit):
    if Q1 == False or Q2 == False: return False
    self.circuit_string += "CX" + " " + str(Q1.stim_id) + " " + str(Q2.stim_id) + "\n"

  def add_H_by_pos(self, pos):
    self.add_H(self.get_qubit_by_pos(pos))
  
  def add_X_error_by_pos(self, prob, pos):
    self.add_X_error(prob, self.get_qubit_by_pos(pos))

  def add_MR_by_pos(self, pos):
    self.add_MR(self.get_qubit_by_pos(pos))

  def add_CZ_by_pos(self, pos1, pos2):
    self.add_CZ(self.get_qubit_by_pos(pos1), self.get_qubit_by_pos(pos2))

  def add_CX_by_pos(self, pos1, pos2):
    self.add_CX(self.get_qubit_by_pos(pos1), self.get_qubit_by_pos(pos2))

  # next: make it a probabilistic Bell measurement
    def add_Bell_measurement(self, q1, q2):
      q1.type = "XX"
      q2.type = "ZZ"
      self.add_CZ(q1, q2)
      self.add_H(q1)