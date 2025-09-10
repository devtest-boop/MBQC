from block import Block
import circuit

class FourStarNetwork(circuit.Circuit):
  def four_star_foliated_surface_code(self):
    self.blocks = []
    self.create_network()
    self.fuse_network(p_fusion_success=0.5)

  def create_network(self):
    # Creates a 4-star resource state network
    for k in range(self.layers):
      for i in range(self.layer_size):
        for j in range(self.layer_size):
          new_block = Block(self, center=[3 + 6*i,3 + 6*j, 3 + 6*k])
          self.blocks.append(new_block)

  def fuse_network(self, p_fusion_success):
    # Adds the probabilistic Bell measurements
    lat = self.lattice
    for q1 in lat.qubits:
      forward = lat.forward(q1.lattice_pos)
      backward = lat.backward(q1.lattice_pos)
      up = lat.up(q1.lattice_pos)
      down = lat.down(q1.lattice_pos)
      left = lat.left(q1.lattice_pos)
      right = lat.right(q1.lattice_pos)

      q_forward = lat.get_qubit_by_pos(forward)
      q_backward = lat.get_qubit_by_pos(backward)
      q_up = lat.get_qubit_by_pos(up)
      q_down = lat.get_qubit_by_pos(down)
      q_left = lat.get_qubit_by_pos(left)
      q_right = lat.get_qubit_by_pos(right)

      # Is the current qubit a center qubit?

      # There should be at least 1 qubit in the neighborhood of the current qubit:

      # There should be at most 2 (?) qubits in the neighborhood of the current qubit:

      if q1.is_center_qubit == False:
        # fuse current qubit with the surrounding qubits
        surrounding_qubits = [q_forward, q_backward, q_left, q_right, q_up, q_down]
        surrounding_qubits = [q for q in surrounding_qubits if q != -1]

        for q2 in surrounding_qubits:
          # Pauli errors before fusion
          self.add_X_error(0.2, q1)
          self.add_Z_error(0.2, q2)

          self.add_prob_Bell_measurement(p_fusion_success, q1, q2)