import random
from matplotlib import pyplot as plt


class Qubit:
  def __init__(self):
    self.Zerror = False
    self.Xerror = False

class Circuit:
  def __init__(self):
    pass
  def make_qubit(self): return Qubit()
  def H(self,q):
    # --X-H--  to --H-Z--
    # --Z-H--  to --H-X--
    if not q.Xerror and not q.Zerror:
      # ----H--  to --H----
      pass
    elif not q.Xerror and q.Zerror:
      # --Z-H--  to --H-X--
      q.Zerror = False; q.Xerror = True
    elif q.Xerror and not q.Zerror:
      # --X-H--  to --H-Z--
      q.Xerror = False; q.Zerror = True
    elif q.Xerror and q.Zerror:
      # -Z-X-H-- to --H-X-Z--
      pass
  def CZ(self,q1,q2):
    # ---.---            ---.-Z-
    #    |        to        |
    # -X-.---            ---.-X-
    if q1.Xerror: q2.Zerror = not q2.Zerror
    if q2.Xerror: q1.Zerror = not q1.Zerror
  def noise(self, p, qubits):
    for q in qubits:
      if random.random() < p: q.Xerror = not q.Xerror
      if random.random() < p: q.Zerror = not q.Zerror
  def logical_error(self):
    # when is a logical error?
    for stabilizer in self.stabilizers:
      flag = False
      for q in stabilizer:
        if q.Zerror: flag = not flag
      if flag: return True
    return False

#    ZX/XZ
# o--o...o--o
#
# output [(-1)ᵐ³ * X₁Z₄, (-1)ᵐ² * Z₁X₄]
def simple_net(p):
  c = Circuit()
  # o  o  o  o
  q1 = c.make_qubit(); q2 = c.make_qubit(); q3 = c.make_qubit(); q4 = c.make_qubit()
  # o--o   o  o
  c.CZ(q1,q2); c.noise(p,[q1,q2])
  # o--o   o--o
  c.CZ(q3,q4); c.noise(p,[q3,q4])
  # o--o...o--o
  # X  Z   X  Z
  # Z  X   Z  X
  c.CZ(q2,q3); c.noise(p,[q2,q3])
  # sign of X₁Z₄ output stabilizers determined by q3
  c.stabilizers = [[q3], [q2]]
  return c

def plot_logical_errors(shots=50, noise_probs=[k/50 for k in range(1,50)]):
  logical_error_rates = []
  # a curve for each noise prob
  for noise in noise_probs:
    logical_errors = 0
    for i in range(shots):
      c = simple_net(noise)
      if c.logical_error(): logical_errors += 1
    logical_error_rates.append(logical_errors/shots)
  plt.plot(noise_probs, logical_error_rates); plt.show()

plot_logical_errors()