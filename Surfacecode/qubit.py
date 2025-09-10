class Qubit:
  def __init__(self, stim_id, lattice_pos):
    self.stim_id = stim_id # comes from global counter
    self.pos = lattice_pos # e.g. [2,3]
    self.type = ""
    self.outcome = False # False means +1 eigenstate
    self.prev_outcome = False