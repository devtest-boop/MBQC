class Qubit:
  def __init__(self, stim_id, lattice_pos):
    self.stim_id = stim_id # comes from global counter
    self.pos = lattice_pos # e.g. [2,3]
    self.type = "" # XX sign or ZZ sign
    self.outcome = False # False means +1 eigenstate