import stim
import random
import numpy as np
from matplotlib import pyplot as plt
from pymatching import Matching

class Qubit:
  def __init__(self, stim_id, pos):
    self.stim_id = stim_id
    self.pos = pos # e.g. [2,3]
    self.type = "" # edge / face
    self.measured_order = False
    self.Zerror = False
    self.Xerror = False
    self.outcome = False

class Cluster:
  def __init__(self,circ,pos,type):
    self.type = type # A (facedown), B (side x), or C (side y)
    if type == "A":
      # q0 = circ.make_qubit([pos[0],   pos[1],   pos[2]  ])
      q1 = circ.make_qubit([pos[0],   pos[1]+1, pos[2]  ])
      q2 = circ.make_qubit([pos[0],   pos[1]-1, pos[2]  ])
      q3 = circ.make_qubit([pos[0]+1, pos[1],   pos[2]  ])
      q4 = circ.make_qubit([pos[0]-1, pos[1],   pos[2]  ])
    elif type == "B":
      # q0 = circ.make_qubit([pos[0],   pos[1],   pos[2]  ])
      q1 = circ.make_qubit([pos[0],   pos[1]+1, pos[2]  ])
      q2 = circ.make_qubit([pos[0],   pos[1]-1, pos[2]  ])
      q3 = circ.make_qubit([pos[0],   pos[1],   pos[2]+1])
      q4 = circ.make_qubit([pos[0],   pos[1],   pos[2]-1])
    elif type == "C":
      # q0 = circ.make_qubit([pos[0],   pos[1],   pos[2]  ])
      q1 = circ.make_qubit([pos[0]+1, pos[1],   pos[2]  ])
      q2 = circ.make_qubit([pos[0]-1, pos[1],   pos[2]  ])
      q3 = circ.make_qubit([pos[0],   pos[1],   pos[2]+1])
      q4 = circ.make_qubit([pos[0],   pos[1],   pos[2]-1])
    circ.CZ(q1,q2); circ.CZ(q1,q3); circ.CZ(q1,q4); circ.H(q1)

class Cell:
  def __init__(self,circ,pos):
    self.circ = circ
    self.pos = pos
    # self.edge_qubits = []
    # facedown clusters
    circ.make_cluster([pos[0],   pos[1],   pos[2]+3], type="A")
    circ.make_cluster([pos[0],   pos[1],   pos[2]-3], type="A")
    circ.make_cluster([pos[0]-3, pos[1]-3, pos[2]  ], type="A")
    circ.make_cluster([pos[0]-3, pos[1]+3, pos[2]  ], type="A")
    circ.make_cluster([pos[0]+3, pos[1]-3, pos[2]  ], type="A")
    circ.make_cluster([pos[0]+3, pos[1]+3, pos[2]  ], type="A")
    # x side clusters 
    circ.make_cluster([pos[0]-3, pos[1],   pos[2]  ], type="B")
    circ.make_cluster([pos[0]+3, pos[1],   pos[2]  ], type="B")
    circ.make_cluster([pos[0],   pos[1]-3, pos[2]-3], type="B")
    circ.make_cluster([pos[0],   pos[1]+3, pos[2]-3], type="B")
    circ.make_cluster([pos[0],   pos[1]-3, pos[2]+3], type="B")
    circ.make_cluster([pos[0],   pos[1]+3, pos[2]+3], type="B")
    # y side clusters
    circ.make_cluster([pos[0],   pos[1]-3, pos[2]  ], type="C")
    circ.make_cluster([pos[0],   pos[1]+3, pos[2]  ], type="C")
    circ.make_cluster([pos[0]-3, pos[1],   pos[2]-3], type="C")
    circ.make_cluster([pos[0]+3, pos[1],   pos[2]-3], type="C")
    circ.make_cluster([pos[0]-3, pos[1],   pos[2]+3], type="C")
    circ.make_cluster([pos[0]+3, pos[1],   pos[2]+3], type="C")

  def measure(self):
    circ = self.circ
    pos = self.pos
    # top face
    qface0 = circ.get_qubit([pos[0]+1,pos[1],  pos[2]+3]); qface0.type = "face"
    qedge0 = circ.get_qubit([pos[0]+2,pos[1],  pos[2]+3]); qedge0.type = "edge"; # self.edge_qubits += qedge0
    circ.Bell_measurement(qface0, qedge0)
    qface1 = circ.get_qubit([pos[0]-1,pos[1],  pos[2]+3]); qface1.type = "face"
    qedge1 = circ.get_qubit([pos[0]-2,pos[1],  pos[2]+3]); qedge1.type = "edge"; # self.edge_qubits += qedge1
    circ.Bell_measurement(qface1, qedge1)
    qface2 = circ.get_qubit([pos[0],  pos[1]+1,pos[2]+3]); qface2.type = "face"
    qedge2 = circ.get_qubit([pos[0],  pos[1]+2,pos[2]+3]); qedge2.type = "edge"; # self.edge_qubits += qedge2
    circ.Bell_measurement(qface2, qedge2)
    qface3 = circ.get_qubit([pos[0],  pos[1]-1,pos[2]+3]); qface3.type = "face"
    qedge3 = circ.get_qubit([pos[0],  pos[1]-2,pos[2]+3]); qedge3.type = "edge"; # self.edge_qubits += qedge3
    circ.Bell_measurement(qface3, qedge3)
    # bottom face
    qface0 = circ.get_qubit([pos[0]+1,pos[1],  pos[2]-3]); qface0.type = "face"
    qedge0 = circ.get_qubit([pos[0]+2,pos[1],  pos[2]-3]); qedge0.type = "edge"; # self.edge_qubits += qedge0
    circ.Bell_measurement(qface0, qedge0)
    qface1 = circ.get_qubit([pos[0]-1,pos[1],  pos[2]-3]); qface1.type = "face"
    qedge1 = circ.get_qubit([pos[0]-2,pos[1],  pos[2]-3]); qedge1.type = "edge"; # self.edge_qubits += qedge1
    circ.Bell_measurement(qface1, qedge1)
    qface2 = circ.get_qubit([pos[0],  pos[1]+1,pos[2]-3]); qface2.type = "face"
    qedge2 = circ.get_qubit([pos[0],  pos[1]+2,pos[2]-3]); qedge2.type = "edge"; # self.edge_qubits += qedge2
    circ.Bell_measurement(qface2, qedge2)
    qface3 = circ.get_qubit([pos[0],  pos[1]-1,pos[2]-3]); qface3.type = "face"
    qedge3 = circ.get_qubit([pos[0],  pos[1]-2,pos[2]-3]); qedge3.type = "edge"; # self.edge_qubits += qedge3
    circ.Bell_measurement(qface3, qedge3)
    # right face
    qface0 = circ.get_qubit([pos[0]+3,pos[1]+1,pos[2]  ]); qface0.type = "face"
    qedge0 = circ.get_qubit([pos[0]+3,pos[1]+2,pos[2]  ]); qedge0.type = "edge"; # self.edge_qubits += qedge0
    circ.Bell_measurement(qface0, qedge0)
    qface1 = circ.get_qubit([pos[0]+3,pos[1]-1,pos[2]  ]); qface1.type = "face"
    qedge1 = circ.get_qubit([pos[0]+3,pos[1]-2,pos[2]  ]); qedge1.type = "edge"; # self.edge_qubits += qedge1
    circ.Bell_measurement(qface1, qedge1)
    qface2 = circ.get_qubit([pos[0]+3,pos[1],  pos[2]+1]); qface2.type = "face"
    qedge2 = circ.get_qubit([pos[0]+3,pos[1],  pos[2]+2]); qedge2.type = "edge"; # self.edge_qubits += qedge2
    circ.Bell_measurement(qface2, qedge2)
    qface3 = circ.get_qubit([pos[0]+3,pos[1],  pos[2]-1]); qface3.type = "face"
    qedge3 = circ.get_qubit([pos[0]+3,pos[1],  pos[2]-2]); qedge3.type = "edge"; # self.edge_qubits += qedge3
    circ.Bell_measurement(qface3, qedge3)
    # left face
    qface0 = circ.get_qubit([pos[0]-3,pos[1]+1,pos[2]  ]); qface0.type = "face"
    qedge0 = circ.get_qubit([pos[0]-3,pos[1]+2,pos[2]  ]); qedge0.type = "edge"; # self.edge_qubits += qedge0
    circ.Bell_measurement(qface0, qedge0)
    qface1 = circ.get_qubit([pos[0]-3,pos[1]-1,pos[2]  ]); qface1.type = "face"
    qedge1 = circ.get_qubit([pos[0]-3,pos[1]-2,pos[2]  ]); qedge1.type = "edge"; # self.edge_qubits += qedge1
    circ.Bell_measurement(qface1, qedge1)
    qface2 = circ.get_qubit([pos[0]-3,pos[1],  pos[2]+1]); qface2.type = "face"
    qedge2 = circ.get_qubit([pos[0]-3,pos[1],  pos[2]+2]); qedge2.type = "edge"; # self.edge_qubits += qedge2
    circ.Bell_measurement(qface2, qedge2)
    qface3 = circ.get_qubit([pos[0]-3,pos[1],  pos[2]-1]); qface3.type = "face"
    qedge3 = circ.get_qubit([pos[0]-3,pos[1],  pos[2]-2]); qedge3.type = "edge"; # self.edge_qubits += qedge3
    circ.Bell_measurement(qface3, qedge3)
    # front face
    qface0 = circ.get_qubit([pos[0]+1,pos[1]+3,pos[2]  ]); qface0.type = "face"
    qedge0 = circ.get_qubit([pos[0]+2,pos[1]+3,pos[2]  ]); qedge0.type = "edge"; # self.edge_qubits += qedge0
    circ.Bell_measurement(qface0, qedge0)
    qface1 = circ.get_qubit([pos[0]-1,pos[1]+3,pos[2]  ]); qface1.type = "face"
    qedge1 = circ.get_qubit([pos[0]-2,pos[1]+3,pos[2]  ]); qedge1.type = "edge"; # self.edge_qubits += qedge1
    circ.Bell_measurement(qface1, qedge1)
    qface2 = circ.get_qubit([pos[0],  pos[1]+3,pos[2]+1]); qface2.type = "face"
    qedge2 = circ.get_qubit([pos[0],  pos[1]+3,pos[2]+2]); qedge2.type = "edge"; # self.edge_qubits += qedge2
    circ.Bell_measurement(qface2, qedge2)
    qface3 = circ.get_qubit([pos[0],  pos[1]+3,pos[2]-1]); qface3.type = "face"
    qedge3 = circ.get_qubit([pos[0],  pos[1]+3,pos[2]-2]); qedge3.type = "edge"; # self.edge_qubits += qedge3
    circ.Bell_measurement(qface3, qedge3)
    # back face
    qface0 = circ.get_qubit([pos[0]+1,pos[1]-3,pos[2]  ]); qface0.type = "face"
    qedge0 = circ.get_qubit([pos[0]+2,pos[1]-3,pos[2]  ]); qedge0.type = "edge"; # self.edge_qubits += qedge0
    circ.Bell_measurement(qface0, qedge0)
    qface1 = circ.get_qubit([pos[0]-1,pos[1]-3,pos[2]  ]); qface1.type = "face"
    qedge1 = circ.get_qubit([pos[0]-2,pos[1]-3,pos[2]  ]); qedge1.type = "edge"; # self.edge_qubits += qedge1
    circ.Bell_measurement(qface1, qedge1)
    qface2 = circ.get_qubit([pos[0],  pos[1]-3,pos[2]+1]); qface2.type = "face"
    qedge2 = circ.get_qubit([pos[0],  pos[1]-3,pos[2]+2]); qedge2.type = "edge"; # self.edge_qubits += qedge2
    circ.Bell_measurement(qface2, qedge2)
    qface3 = circ.get_qubit([pos[0],  pos[1]-3,pos[2]-1]); qface3.type = "face"
    qedge3 = circ.get_qubit([pos[0],  pos[1]-3,pos[2]-2]); qedge3.type = "edge"; # self.edge_qubits += qedge3
    circ.Bell_measurement(qface3, qedge3)

class Circuit:
  def __init__(self,noise,side):
    self.stim_id = 0
    self.circuit_string = ""
    self.stim_circuit = -1
    self.measured = []
    self.qubits = []
    self.side = side
    # self.primal_syndrome = []
    # self.primal_check_matrix = np.zeros(side*side*side, 4*6)
    # make qubits and measure
    self.make_cells_and_measure()
    self.make_outcomes()
    # self.compute_primal_syndrome()
  def make_qubit(self,pos):
    self.stim_id += 1
    q = self.get_qubit(pos)
    if q: return q
    new_q = Qubit(pos, self.stim_id)
    self.qubits.append(new_q)
    return new_q
  def get_qubit(self,pos):
    for q in self.qubits:
      if q.pos == pos: return q
    return False
  def make_cluster(self,pos,type): Cluster(self,pos,type)
  def X(self,q):  self.circuit_string += "X" + " " + str(q.stim_id) + "\n"
  def Z(self,q):  self.circuit_string += "Z" + " " + str(q.stim_id) + "\n"
  def H(self,q):
    self.circuit_string += "H" + " " + str(q.stim_id) + "\n"
    # --X-H--  to --H-Z--
    if q.Xerror and not q.Zerror: q.Zerror = True;  q.Xerror = False
    # --Z-H--  to --H-X--
    if q.Zerror and not q.Xerror: q.Zerror = False; q.Xerror = True
  def CZ(self,q1,q2): # add noise here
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
  def Bell_measurement(self,q1,q2):
    if q1.measured_order == False and q2.measured_order == False:
      self.CZ(q1,q2); self.MX(q1); self.MX(q2)
  def noise(self,p,qubits):
    for q in qubits:
      if random.random() < p: self.X(q); q.Xerror = not q.Xerror
      if random.random() < p: self.Z(q); q.Zerror = not q.Zerror
  def make_cells_and_measure(self):
    for x,y,z in zip(range(self.side), range(self.side), range(self.side)):
      c = Cell(self,pos=[6*x,6*y,6*z])
      c.measure()
  def make_outcomes(self):
    self.stim_circuit = stim.Circuit(self.circuit_string)
    outcomes = self.stim_circuit.compile_sampler().sample(shots=1)[0]
    for q in self.measured: q.outcome = outcomes[q.measured_order]
  # def make_check_matrix(self):
  #   # assumes check_matrix is initialized as empty list of lists
  #   i = 0
  #   for x,y,z in zip(range(self.side),range(self.side),range(self.side)):
  #     for q in self.get_cell_qubits(pos=[x,y,z]):
  #       if q.type == "face": self.check_matrix[i] += True
  #       elif q.type == "edge": self.check_matrix[i] += False
  #     i += 1
  # def evaluate_and_process_checks(self):
  #   # here evaluate the primal and dual syndrome vector
  #   syndrome1 = self.compute_primal_syndrome()
  #   # graph matching to get likely error path.
  #   m = Matching(self.check_matrix)
  #   decoded_vector = m.decode(syndrome1)
  #   # flip Zerror of one of its appropriate qubits.
  #   #   does this fix the error?
  #   #   does the rate of logical errors decrease?
  #   i = 0
  #   for x,y,z in zip(range(self.side), range(self.side), range(self.side)):
  #     if decoded_vector[i]:
  #       q = self.get_cell_qubit([x,y,z])[0]
  #       q.Zerror = not q.Zerror
  #     i+=1
  # def compute_check(self,pos):
  #   # primal check or dual check depends on the starting position
  #   flag = False
  #   # face qubits contain the outcome of XZ
  #   positions = [
  #       [pos[0]  , pos[1]+2, pos[2]+3],  # top face (z=+3)
  #       [pos[0]  , pos[1]-2, pos[2]+3],
  #       [pos[0]+2, pos[1]  , pos[2]+3],
  #       [pos[0]-2, pos[1]  , pos[2]+3],
  #       [pos[0]  , pos[1]+2, pos[2]-3],  # bottom face (z=-3)
  #       [pos[0]  , pos[1]-2, pos[2]-3],
  #       [pos[0]+2, pos[1]  , pos[2]-3],
  #       [pos[0]-2, pos[1]  , pos[2]-3],
  #       [pos[0]+2, pos[1]+3, pos[2]  ],  # front face (y=+3)
  #       [pos[0]-2, pos[1]+3, pos[2]  ],
  #       [pos[0]  , pos[1]+3, pos[2]+2],
  #       [pos[0]  , pos[1]+3, pos[2]-2],
  #       [pos[0]+2, pos[1]-3, pos[2]  ],  # back face (y=-3)
  #       [pos[0]-2, pos[1]-3, pos[2]  ],
  #       [pos[0]  , pos[1]-3, pos[2]+2],
  #       [pos[0]  , pos[1]-3, pos[2]-2],
  #       [pos[0]+3, pos[1]+2, pos[2]  ],  # right face (x=+3)
  #       [pos[0]+3, pos[1]-2, pos[2]  ],
  #       [pos[0]+3, pos[1]  , pos[2]+2],
  #       [pos[0]+3, pos[1]  , pos[2]-2],
  #       [pos[0]-3, pos[1]+2, pos[2]  ],  # left face (x=-3)
  #       [pos[0]-3, pos[1]-2, pos[2]  ],
  #       [pos[0]-3, pos[1]  , pos[2]+2],
  #       [pos[0]-3, pos[1]  , pos[2]-2]
  #   ]
  #   for p in positions:
  #     if self.get_qubit(p).outcome == True: flag = not flag
  #   return flag

  # def compute_primal_syndrome(self):
  #   # go through cells in order and compute their checks
  #   for x,y,z in zip(range(self.side), range(self.side), range(self.side)):
  #     self.primal_syndrome += self.compute_check(pos=[x,y,z])

  # def compute_dual_syndrome(self):
  #   ... # same but self.second_syndrome += self.compute_check(pos=[x,y,z])

  def logical_error(self): # we do not process checks yet
    # go through all edge qubits and face qubits
    # if q.Zerror then toggle flag
    # if final flag is true then logical error
    flagX = False; flagZ = False
    for q in self.qubits:
      if q.type == "edge" and q.Zerror: flagX = not flagX
      elif q.type == "face" and q.Zerror: flagZ = not flagZ
    return flagX or flagZ
    # observe logical error with changing noise_prob
    return parity


def plot_logical_errors(shots=50, noise_probs=[1/k for k in range(1,10)]):
  logical_error_rates = []
  # a curve for each noise prob
  for noise in noise_probs:
    logical_errors = 0
    for i in range(shots):
      c = Circuit(noise, side=3)
      # print("checks", c.evaluate_checks())
      if c.logical_error(): logical_errors += 1
    logical_error_rates.append(logical_errors/shots)
  plt.plot(noise_probs, logical_error_rates); plt.show()

plot_logical_errors()