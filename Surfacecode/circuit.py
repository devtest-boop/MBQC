import stim
import numpy as np

from lattice import Lattice


class Circuit:
  def __init__(self, noise, distance, rounds=7):
    self.lattice = Lattice(2 * distance - 1, 2 * distance - 1)
    self.stim_circuit = -1
    self.noise = noise
    self.rounds = rounds
    self.actual_X_errors = []
    self.actual_Z_errors = []
    self.outcomes = -1

    lat = self.lattice
    # Xsyndrome qubits are on even columns and odd rows
    self.X_qs = [q for q in lat.qubits if q.pos[0] % 2 == 0 and q.pos[1] % 2 == 1]
    self.Z_qs = [q for q in lat.qubits if q.pos[0] % 2 == 1 and q.pos[1] % 2 == 0]
    self.data_qs = [q for q in lat.qubits if q not in self.X_qs and q not in self.Z_qs]

    # initialize parity check matrices
    self.Hx = np.zeros((distance * (distance - 1), distance**2 + (distance - 1)**2),dtype=int)
    self.Hz = np.zeros((distance * (distance - 1), distance**2 + (distance - 1)**2),dtype=int)

    for i in range(len(self.X_qs)):
      Xq = self.X_qs[i]
      Xq.type = "Xsyndrome"
      for neighbour in lat.neighbourhood(Xq.pos):
        j = self.data_qs.index(lat.get_qubit_by_pos(neighbour))
        self.Hx[i, j] = 1

    for i in range(len(self.Z_qs)):
      Zq = self.Z_qs[i]
      Zq.type = "Zsyndrome"
      for neighbour in lat.neighbourhood(Zq.pos):
        j = self.data_qs.index(lat.get_qubit_by_pos(neighbour))
        self.Hz[i, j] = 1

    # add the gates
    for _ in range(rounds):
      self.surface_code_round()

    # run circuit and gather outcomes
    self.make_stim_circuit()
    self.outcomes = self.stim_circuit.compile_sampler().sample(shots=1)[0]

  def make_stim_circuit(self):
    self.stim_circuit = stim.Circuit(self.lattice.circuit_string)

  def surface_code_round(self):
    lat = self.lattice
    self.actual_X_errors.append([])
    self.actual_Z_errors.append([])

    # CX gates of the X checks
    for i in range(self.Hx.shape[0]):
      X_q_pos = self.X_qs[i].pos
      # indices of the checked data qubits
      dq_indices = np.where(self.Hx[i])[0]
      for j in dq_indices:
        dq_pos = self.data_qs[j].pos
        lat.add_H_by_pos(X_q_pos)
        lat.add_CX_by_pos(X_q_pos, dq_pos)
        lat.add_H_by_pos(X_q_pos)

    # CZ gates of Z checks
    for i in range(self.Hz.shape[0]):
      Z_q_pos = self.Z_qs[i].pos
      # indices of the checked data qubits
      dq_indices = np.where(self.Hz[i])[0]
      for j in dq_indices:
        dq_pos = self.data_qs[j].pos
        lat.add_H_by_pos(Z_q_pos)
        lat.add_CZ_by_pos(Z_q_pos, dq_pos)
        lat.add_H_by_pos(Z_q_pos)

    # Noise on the data qubits before measurements
    for q in self.data_qs:
      if lat.add_X_error(self.noise, q):
        self.actual_X_errors[-1].append(q.pos)
      if lat.add_Z_error(self.noise, q):
        self.actual_Z_errors[-1].append(q.pos)
    # Where else can there be noise?

    # measure at the end of each round
    for q in self.X_qs + self.Z_qs:
      self.lattice.add_MR(q)