class Qubit:
  def __init__(self, stim_id, lattice_pos):
    self.stim_id = stim_id # comes from global counter
    self.lattice_pos = lattice_pos # e.g. [2,3,400]
    self.is_center_qubit = False
    self.outcome = -1
    self.applied_gates = []