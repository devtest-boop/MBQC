import stim

import lattice

class Circuit:
  def __init__(self, noise, distance=10, size=2, layers=4):
    self.noise = noise
    self.distance = distance
    self.size = size
    self.layers = layers
    self.stim_circuit = -1

    # allowed values of distance?
    self.lattice = lattice.Lattice(distance+2, distance+2, layers)

    self.foliated_surface_code(size=size)

  def make_stim_circuit(self):
    self.stim_circuit = stim.Circuit(self.lattice.circuit_string)

  def foliated_surface_code(self, size=2):
    for i in range(self.layers):
      if i % 2 == 0: self.create_layer(i, size=size, type="Zsyndrome")
      else:          self.create_layer(i, size=size, type="Xsyndrome")
      if i > 0: self.connect_layers(i-1, i) # connect them like this or do a Bell measurement or do a teleporation?
      # a new function called teleport sounds cool
      # a new function called double_teleport calls add_Bell_measurement
      # a Bell measurement in hardware
  
  def create_layer(self, k, size=2, type="Zsyndrome"):
    lat = self.lattice
    for i in range(size):
      for j in range(size):
        if   type=="Zsyndrome": center = [1+2*i, 1+2*j, k]
        elif type=="Xsyndrome": center = [1+2*i+1, 1+2*j+1, k]
        lat.create_qubit_at_pos(center, type=type)
        lat.add_H_by_pos(center)
        for pos in lat.neighbourhood(center):
          lat.create_qubit_at_pos(pos)
          lat.add_H_by_pos(pos)

    # Noise
    for q in lat.qubits:
      if q.lattice_pos[2] == k:
        lat.add_X_error(self.noise, q)
        lat.add_Z_error(self.noise, q)
    # Where else can there be noise?

  def connect_layers(self, layer1, layer2):
    # CZ between each qubit and the one above if exists
    layer1qubits = [q for q in self.lattice.qubits if q.lattice_pos[2] == layer1]
    for q in layer1qubits:
      q_pos = q.lattice_pos
      q_above = self.lattice.get_qubit_by_pos([q_pos[0], q_pos[1], q_pos[2]+1])
      if q_above: self.lattice.add_CZ(q, q_above)

  def measure_all(self):
    qs = self.lattice.qubits
    for q in qs: self.lattice.add_MR(q)
    self.make_stim_circuit()
    outcomes = self.stim_circuit.compile_sampler().sample(shots=1)[0]
    for i in range(len(qs)): qs[i].outcome = outcomes[i]
    return outcomes

  # Noise on the data qubits at the end of each round.
  
  # Where else can there be noise?

# Each cell takes 3x3 space:
# cell_width = 3
#    O
#    |
# O--O--O
#    |
#    O

#________________
#    O     O     |
#    |     |     |
# O--O--O--O--O  |
#    |     |     |
#    O     O     |
#    |     |     |
# O--O--O--O--O  |
#    |     |     |
#    O     O     |
#________________|

# Similar to Z layer but shifted +1 in x and +1 in y.

#      O     O
#______+_____+___
#   O--O--O--O--O|
#      |     |   |
#      O     O   |
#      |     |   |
#   O--O--O--O--O|
#      |     |   |
#      O     O   |
#                |
#                |
#________________|