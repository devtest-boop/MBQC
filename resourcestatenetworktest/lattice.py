import random
from qubit import Qubit

class Lattice:
  def __init__(self):
    self.qubits = []
    self.stim_id_counter = 0
    self.circuit_string = ""
    self.create_lattice()

  def create_lattice(self):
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
    #render from top to bottom
    self.create_qubit_at_pos([0,1])
    self.create_qubit_at_pos([0,3])
    self.create_qubit_at_pos([1,1])
    self.create_qubit_at_pos([1,3])
    self.create_qubit_at_pos([2,1])
    self.create_qubit_at_pos([2,3])
    self.create_qubit_at_pos([3,0])
    self.create_qubit_at_pos([3,1])
    self.create_qubit_at_pos([3,3])
    self.create_qubit_at_pos([3,4])
    self.create_qubit_at_pos([4,1])
    self.create_qubit_at_pos([4,3])
    self.create_qubit_at_pos([5,1])
    self.create_qubit_at_pos([5,3])
    self.create_qubit_at_pos([6,1])
    self.create_qubit_at_pos([6,3])

  def create_qubit_at_pos(self, pos):
    if not pos: return False
    for q in self.qubits:
      if pos == q.pos: return False
    self.qubits.append(Qubit(self.stim_id_counter, pos))
    self.stim_id_counter += 1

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
  def add_Bell_measurement_by_pos(self, pos1, pos2):
    q1 = self.get_qubit_by_pos(pos1)
    q2 = self.get_qubit_by_pos(pos2)
    q1.type = "XX"
    q2.type = "ZZ"
    self.add_CX(q1, q2)
    self.add_H(q1)