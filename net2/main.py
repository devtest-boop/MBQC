import stim
import random
from matplotlib import pyplot as plt


class Qubit:
  def __init__(self, stim_id):
    self.stim_id = stim_id
    self.measured_order = -1
    self.Zerror = False
    self.Xerror = False
    self.outcome = False

class Circuit:
  def __init__(self):
    self.stim_id = 0
    self.stim_circuit = -1
    self.circuit_string = ""
    self.measured = []

  def make_qubit(self): self.stim_id += 1;  return Qubit(self.stim_id)
  def X(self,q):  self.circuit_string += "X" + " " + str(q.stim_id) + "\n"
  def Z(self,q):  self.circuit_string += "Z" + " " + str(q.stim_id) + "\n"
  def H(self,q):
    self.circuit_string += "H" + " " + str(q.stim_id) + "\n"
    # --X-H--  to --H-Z--
    q.Xerror = not q.Xerror
    # --Z-H--  to --H-X--
    q.Zerror = not q.Zerror
  def CZ(self,q1,q2):
    self.circuit_string += "CZ" + " " + str(q1.stim_id) + " " + str(q2.stim_id) + "\n"
    # ---.---            ---.-Z-
    #    |        to        |
    # -X-.---            ---.-X-
    if q1.Xerror: q2.Zerror = not q2.Zerror
    if q2.Xerror: q1.Zerror = not q1.Zerror
  def MR(self,q):
    self.circuit_string += "MR" + " " + str(q.stim_id) + "\n"
    q.measured_order = len(self.measured)
    self.measured.append(q)
  def MX(self,q): self.H(q);  self.MR(q)
  
  def noise(self, p, qubits):
    for q in qubits:
      if random.random() < p: self.X(q); q.Xerror = not q.Xerror
      if random.random() < p: self.Z(q); q.Zerror = not q.Zerror
  def make_outcomes(self):
    self.stim_circuit = stim.Circuit(self.circuit_string)
    # stim returns outcome list with order in which add_MR was called.
    outcomes = self.stim_circuit.compile_sampler().sample(shots=1)[0]
    # assign outcomes to qubits for convenience
    for q in self.measured:
      q.outcome = outcomes[q.measured_order]
 
  def evaluate_checks(self):
    res = []
    flag = False
    for c in self.checks:
      for q in c:
        if q.outcome: flag = not flag # assumes q.outcome = True corresponds to -1
      res.append(flag)
    return res

  def logical_error(self):
    for stabilizer in self.stabilizers:
      flag = False
      for q in stabilizer:
        if q.Zerror: flag = not flag
      if flag: return True
    return False


#           XX/ZZ
#       ₃ o.......o ₄        
#         |       |       
#   ₁ o---o₂......₅o---o ₆
#
# output [(-1)ᵐ⁴⁺ᵐ² Z₁Z₂ , (-1)ᵐ⁵ X₁X₂]
#
# checks [Z₂⊗Z₅⊗X₃⊗X₄]
def net_with_loop(p, correct_errors=False):
  # q5.outcome * q3.outcome = +1
  # if q3.outcome != q5.outcome: check_flag = True
  c = Circuit()
  #       ₃ o       o ₄    
  #                        
  #   ₁ o   o₂     ₅o   o ₆
  q1 = c.make_qubit();  q2 = c.make_qubit();  q3 = c.make_qubit()
  q4 = c.make_qubit();  q5 = c.make_qubit();  q6 = c.make_qubit()

  #             ₃ o Z   Z o ₄       
  #               |       |      
  #        Z₁ o---o₂X   X₅o---o ₆Z      
  
  
  #             ₃ o       o ₄       
  #               |       |      
  #        X₁ o---o₂Z   Z₅o---o ₆X     

  c.stabilizers = [[q4,q2], [q5]] 


  #             ₃ o X   X o ₄       
  #               |       |      
  #         ₁ o---o₂Z   Z₅o---o ₆      

  c.checks = [[q5,q3]]

  # possible strategy to use checks to resist logical errors:
  # assume q5 is always triggered qubit.
  # toggle its Zerror flag.
  # then count logical errors like before.
  # parity of X₃X₄ (on q) and Z₁Z₆ must be positive
  c.CZ(q1,q2); c.noise(p,[q1,q2])
  c.CZ(q2,q3); c.noise(p,[q2,q3])
  c.CZ(q4,q5); c.noise(p,[q4,q5])
  c.CZ(q5,q6); c.noise(p,[q5,q6])
  #       ₃ o.......o ₄     
  #         |       |       
  #   ₁ o---o₂......₅o---o ₆
  c.H(q4); c.CZ(q3,q4); c.noise(p,[q3,q4])
  c.H(q5); c.CZ(q2,q5); c.noise(p,[q2,q5])
  c.MX(q2); c.MX(q3); c.MX(q4); c.MX(q5)

  c.make_outcomes()

  # apply fix based on check and strategy
  if correct_errors:
    checks = c.evaluate_checks()
    # if the check is flipped, then  Z₂Z₅X₃X₄ has -1 parity
    # Z₂Z₅ parity is determined by q₅ outcome
    # X₃X₄ is determined by q₃ outcome
    # if check is triggered then q₅ outcome flipped or q₃ outcome flipped
    # so we flip them back
    # if checks[0]: q5.Zerror = not q5.Zerror
    # if checks[0]: q3.Zerror = not q3.Zerror

  return c


def plot_logical_errors(shots=100, noise_probs=[k/100 for k in range(1,50)]):
  logical_error_rates_without_correction = []
  logical_error_rates_with_correction = []
  # a curve for each noise prob
  for noise in noise_probs:
    logical_errors_without_correction = 0
    logical_errors_with_correction = 0
    for i in range(shots):
      c = net_with_loop(noise)
      d = net_with_loop(noise, correct_errors=True)
      # print("check", c.evaluate_checks())
      if c.logical_error(): logical_errors_without_correction += 1
      if d.logical_error(): logical_errors_with_correction += 1
    logical_error_rates_without_correction.append(logical_errors_without_correction/shots)
    logical_error_rates_with_correction.append(logical_errors_with_correction/shots)
  plt.plot(noise_probs, logical_error_rates_without_correction, label="no error correction")
  plt.plot(noise_probs, logical_error_rates_with_correction, label="with error correction")
  plt.legend()
  plt.show()


plot_logical_errors()