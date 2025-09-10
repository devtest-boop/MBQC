import qubit

class Lattice:
  def __init__(self, length, width, height):
    self.l = length
    self.w = width
    self.h = height
    self.qubits = []
    self.stim_id_counter = 0

  def create_qubit_at_pos(self, pos):
    if not pos: return False
    for q in self.qubits:
      if q.lattice_pos == pos: return False
    self.qubits.append(qubit.Qubit(self.stim_id_counter, pos))
    self.stim_id_counter += 1

  def get_qubit_by_pos(self, pos):
    for q in self.qubits:
      if q.lattice_pos == pos:
        return q
    return False

  def left(self, pos):
    if not pos or pos[0] == 0: return False
    else: return [pos[0]-1, pos[1], pos[2]]

  def right(self, pos):
    if not pos or pos[0] == self.l-1: return False
    else: return [pos[0]+1, pos[1], pos[2]]

  def down(self, pos):
    if not pos or pos[1] == 0: return False
    else: return [pos[0], pos[1]-1, pos[2]]

  def up(self, pos):
    if not pos or pos[1] == self.w-1: return False
    else: return [pos[0], pos[1]+1, pos[2]]

  def backward(self, pos):
    if not pos or pos[2] == self.h-1: return False
    else: return [pos[0], pos[1], pos[2]-1]

  def forward(self, pos):
    if not pos or pos[2] == self.h+1: return False
    else: return [pos[0], pos[1], pos[2]+1]