from cluster import Cluster

class Block:
  # 4-star unit cell
  def __init__(self, network, center):
    # self.qubits = []
    self.clusters = []
    self.center = center
    self.network = network
    self.primal_check = False
    self.dual_check = False

    self.create_block(center=center)

  def create_block(self, center=[3,3,3]):
    # Creates a 4-star unit cell
    x = center[0]
    y = center[1]
    z = center[2]

    self.clusters.append(Cluster(self.network, [x, y-3, z-3], type=1))
    self.clusters.append(Cluster(self.network, [x, y+3, z-3], type=1))
    self.clusters.append(Cluster(self.network, [x, y-3, z+3], type=1))
    self.clusters.append(Cluster(self.network, [x, y+3, z+3], type=1))

    self.clusters.append(Cluster(self.network, [x-3, y, z-3], type=2))
    self.clusters.append(Cluster(self.network, [x-3, y, z+3], type=2))
    self.clusters.append(Cluster(self.network, [x+3, y, z-3], type=2))
    self.clusters.append(Cluster(self.network, [x+3, y, z+3], type=2))

    self.clusters.append(Cluster(self.network, [x-3, y-3, z], type=3))
    self.clusters.append(Cluster(self.network, [x-3, y+3, z], type=3))
    self.clusters.append(Cluster(self.network, [x+3, y-3, z], type=3))
    self.clusters.append(Cluster(self.network, [x+3, y+3, z], type=3))

    self.clusters.append(Cluster(self.network, [x-3, y, z], type=1))
    self.clusters.append(Cluster(self.network, [x+3, y, z], type=1))

    self.clusters.append(Cluster(self.network, [x, y-3, z], type=2))
    self.clusters.append(Cluster(self.network, [x, y+3, z], type=2))

    self.clusters.append(Cluster(self.network, [x, y, z-3], type=3))
    self.clusters.append(Cluster(self.network, [x, y, z+3], type=3))
  
  # def get_center_qubits(self):
  #   return [q for q in self.qubits if q.is_center_qubit]

  # def get_arm_qubits(self):
  #   return [q for q in self.qubits if not q.is_center_qubit]

  # def get_number_of_qubits(self):
  #   return len(self.qubits)

  def remove_qubits_sticking_out(self):
    # Call this right after new qubits are 
    # added to the block. Perhaps as part of 
    # an add_qubits class method..

    # Call it before using get_center_qubits or get_arm_qubits;
    pruned_list = []
    all_qubits = []
    for c in self.clusters:
      all_qubits.extend(c.qubits)
    for q in all_qubits:
      x = q.lattice_pos[0]
      y = q.lattice_pos[1]
      z = q.lattice_pos[2]
      x0 = self.center[0]
      y0 = self.center[1]
      z0 = self.center[2]
      # print("Man dist: ", abs(x-x0), abs(y-y0), abs(z-z0))
      if max(abs(x-x0), abs(y-y0), abs(z-z0)) != 4:
        pruned_list.append(q)
    return pruned_list

  def get_block_qubits(self):
    return self.remove_qubits_sticking_out()

  # def get_face_qubits(self):
  #   # Face qubits are the ones around
  #   # a center qubit with 4 surrounding qubits;
  #   # What if a qubit was lost?
  #   face_qubits = []
  #   for q in self.get_center_qubits():
  #     surrounding_qubits = self.get_surrounding_qubits(q)
  #     if len(surrounding_qubits) == 4:
  #       face_qubits.join(surrounding_qubits)
  #   return face_qubits

  # def get_edge_qubits(self):
  #   return [q for q in self.get_block_qubits() if q not in self.get_face_qubits()]
    
  # def get_surrounding_qubits(self, qubit):
  #   x = qubit.lattice_pos[0]
  #   y = qubit.lattice_pos[1]
  #   z = qubit.lattice_pos[2]
  #   surrounding_qubits = []
  #   for q in self.get_block_qubits():
  #     qx = q.lattice_pos[0]
  #     qy = q.lattice_pos[1]
  #     qz = q.lattice_pos[2]
  #     # get all qubits a manhatten dist 1 away
  #     if min(abs(x-qx), abs(y-qy), abs(z-qz)) == 1:
  #       surrounding_qubits.append(q)
  #   return surrounding_qubits

  def get_block_clusters(self):
    return self.clusters

# Bell measurements per unit cell (block): 4 measurements per face * 6 faces = 24 measurements. Each measurement consists on two outcomes from two measured qubits. So we should have 2 * 24 = 48 outcomes in a block, plus the outcomes on the center qubits; Total: 48 + 18 = 66. This should be the same as len(self.qubits).

# If you add also qubits sticking out of the block, then the block contains at most: 66 + 2*12 = 90 qubits because there are 12 edges in a block and 2 qubits can stick out from each;

# Do not add qubits that are sticking out of the block;

# How to get a handle on them? Then we can remove them; Their position relative to the center of the block; Are the qubit sticking out farther from self.center than the other qubits?

# If self.center = [3,3,3], then all the qubits sticking out are the same manhatten distance away: 4. The farthest block qubit is 

# Later release: A block may have empty places, either because the qubits were lost before we could measure them, or because they lie on the edge of the lattice and there are no adjacent blocks; They contain the qubits sticking out from the blocks lying at the edges of the lattice;

  # Checks of the block
  def compute_checks(self):
    for c in self.get_block_clusters():
      if c.is_face_cluster:
        for q in c.qubits:
          if not q.is_center_qubit:
            if q.outcome == 1:
              self.primal_check = not self.primal_check
          else:
            ...
      else:
        for q in c.qubits:
          if not q.is_center_qubit:
            if q.outcome == 1:
              self.dual_check = not self.dual_check
          else:
            ...
    # print([self.primal_check, self.dual_check])
    return [self.primal_check, self.dual_check]

  # "ideal" checks
  # def compute_checks_from_applied_gates(self):
  #   actual_primal_check = False
  #   actual_dual_check = False
  #   for c in self.get_block_clusters():
  #     for q in c.qubits:
  #       if not q.is_center_qubit:
  #         for gate in q.applied_gates:
  #           if gate == "X":
  #             if c.is_face_cluster:
  #               actual_primal_check = not actual_primal_check
  #             else:
  #               actual_dual_check = not actual_dual_check
  #           elif gate == "Z":
  #             if c.is_face_cluster:
  #               actual_primal_check = not actual_primal_check
  #             else:
  #               actual_dual_check = not actual_dual_check
  #       else:
  #         ...
  #   return [actual_primal_check, actual_dual_check]

  def compute_checks_from_applied_gates(self):
    actual_primal_check = False
    actual_dual_check = False
    for c in self.get_block_clusters():
      if c.is_face_cluster:
        for q in c.qubits:
          if not q.is_center_qubit:
            if 'X' in q.applied_gates:
              actual_primal_check = not actual_primal_check
            if 'Z' in q.applied_gates:
              actual_dual_check = not actual_dual_check
          else:
            ...
      else:
        for q in c.qubits:
          # print(q.applied_gates)
          if not q.is_center_qubit:
            if 'X' in q.applied_gates:
              actual_dual_check = not actual_dual_check
            if 'Z' in q.applied_gates:
              actual_primal_check = not actual_primal_check
          else:
            ...
    return [actual_primal_check, actual_dual_check]