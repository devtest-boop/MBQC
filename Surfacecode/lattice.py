import random
from qubit import Qubit

class Lattice:
  # Creates a 2D surface code lattice
  def __init__(self, width, height):
    self.w = width
    self.h = height
    self.qubits = []
    self.stim_id_counter = 0
    self.circuit_string = ""
    self.create_lattice(width, height)

  def create_lattice(self, width, height):
    for x in range(width):
      for y in range(height):
        self.create_qubit_at_pos([x,y])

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

  def left(self, pos):
    if pos[0] == 0: return False
    else: return [pos[0]-1, pos[1]]

  def right(self, pos):
    if pos[0] == self.w-1: return False
    else: return [pos[0]+1, pos[1]]

  def up(self, pos):
    if pos[1] == 0: return False
    else: return [pos[0], pos[1]-1]

  def down(self, pos):
    if pos[1] == self.h-1: return False
    else: return [pos[0], pos[1]+1]

  def neighbourhood(self, pos):
    res = []
    if self.left(pos): res.append(self.left(pos))
    if self.right(pos): res.append(self.right(pos))
    if self.up(pos): res.append(self.up(pos))
    if self.down(pos): res.append(self.down(pos))
    return res