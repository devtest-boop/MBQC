import random
from qubit import Qubit

class Lattice:
  def __init__(self, length, width, height):
    self.l = length
    self.w = width
    self.h = height
    self.qubits = []
    self.stim_id_counter = 0
    self.circuit_string = ""

  def create_qubit_at_pos(self, pos, type=""):
    if pos == False: return False
    for q in self.qubits:
      if q.lattice_pos == pos: return False
    new_q = Qubit(self.stim_id_counter, pos, type=type)
    self.qubits.append(new_q)
    self.stim_id_counter += 1
    return new_q

  def get_qubit_by_pos(self, pos):
    for q in self.qubits:
      if q.lattice_pos == pos: return q
    return False

  def add_X_error(self, prob, q: Qubit):
    # self.circuit_string += "X_error(" + str(prob) +")" + " " + str(Q.stim_id) + "\n"
    if random.random() < prob:
      self.circuit_string += "X" + " " + str(q.stim_id) + "\n"
      q.X_error = True
  
  def add_Z_error(self, prob, q: Qubit):
    # self.circuit_string += "Z_error(" + str(prob) +")" + " " + str(Q.stim_id) + "\n"
    if random.random() < prob:
      self.circuit_string += "Z" + " " + str(q.stim_id) + "\n"
      q.Z_error = True

  def add_H(self, q: Qubit):
    self.circuit_string += "H" + " " + str(q.stim_id) + "\n"

  def add_MR(self, q: Qubit):
    self.circuit_string += "MR" + " " + str(q.stim_id) + "\n" 
    # MR measures then resets.

  def add_CZ(self, q1: Qubit, q2: Qubit):
    self.circuit_string += "CZ" + " " + str(q1.stim_id) + " " + str(q2.stim_id) + "\n"

  def add_CX(self, q1: Qubit, q2: Qubit):
    self.circuit_string += "CX" + " " + str(q1.stim_id) + " " + str(q2.stim_id) + "\n"

  def add_prob_Bell_measurement(self, p, q1: Qubit, q2: Qubit):
    # Aka fusion gate
    # With prob. p perform a Bell measurement
    # and otherwise measure in computational basis.
    if random.random() < p:
        self.add_CX(q1, q2)
        self.add_H(q1)

  def add_X_error_by_pos(self, prob, pos):
    self.add_X_error(prob, self.get_qubit_by_pos(pos))

  def add_H_by_pos(self, pos):
    if pos: self.add_H(self.get_qubit_by_pos(pos))

  def add_MR_by_pos(self, pos):
    self.add_MR(self.get_qubit_by_pos(pos))

  def add_CZ_by_pos(self, pos1, pos2):
    self.add_CZ(self.get_qubit_by_pos(pos1), self.get_qubit_by_pos(pos2))

  def add_CX_by_pos(self, pos1, pos2):
    self.add_CX(self.get_qubit_by_pos(pos1), self.get_qubit_by_pos(pos2))

  def left(self, pos):
    if pos[0] == 0: return False
    else: return [pos[0]-1, pos[1], pos[2]]

  def right(self, pos):
    if pos[0] == self.l-1: return False
    else: return [pos[0]+1, pos[1], pos[2]]

  def backward(self, pos):
    if pos[1] == 0: return False
    else: return [pos[0], pos[1]-1, pos[2]]

  def forward(self, pos):
    if pos[1] == self.w-1: return False
    else: return [pos[0], pos[1]+1, pos[2]]

  def down(self, pos):
    if pos[2] == 0: return False
    else: return [pos[0], pos[1], pos[2]-1]

  def up(self, pos):
    if pos[2] == self.h-1: return False
    else: return [pos[0], pos[1], pos[2]+1]

  def neighbourhood(self, pos):
    return [self.left(pos),
            self.right(pos),
            self.up(pos),
            self.down(pos)]