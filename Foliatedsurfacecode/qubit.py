class Qubit:
  def __init__(self, stim_id, lattice_pos, type=""):
    self.stim_id = stim_id # comes from global counter
    self.lattice_pos = lattice_pos # e.g. [2,3,400]
    self.outcome = -1
    self.X_error = False
    self.Z_error = False
    self.type = type # "Xsyndrome", "Zsyndrome", or data ("")
    # self.teleportation_corrections = ""