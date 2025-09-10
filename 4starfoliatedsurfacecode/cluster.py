class Cluster:
  def __init__(self, network, center, type):
    self.network = network
    self.is_face_cluster = False # set this when creating the cluster
    self.qubits = self.create_4_star_state(center, type)

  def create_4_star_state(self, center, type=1):
    lat = self.network.lattice
    # The type determines the orientation
    forward = lat.forward(center)
    backward = lat.backward(center)
    up = lat.up(center)
    down = lat.down(center)
    left = lat.left(center)
    right = lat.right(center)
    if type==1:
      return self.create_4_star_state_with_pos([center, forward, backward, up, down])
    elif type==2:
      return self.create_4_star_state_with_pos([center, left, right, forward, backward])
    elif type==3:
      # Type 3: flat
      return self.create_4_star_state_with_pos([center, left, right, up, down])
    else:
      print("Unknown type")
      return []
  
  def create_4_star_state_with_pos(self, positions):
    lat = self.network.lattice
    # print("5 positions needed to create 4-star state")
    if len(positions) < 5: return False

    for pos in positions: lat.create_qubit_at_pos(pos)
    
    try:
      # Get the center qubit
      q_center = lat.get_qubit_by_pos(positions[0])
      
      # Mark it as a center qubit, we need this later
      q_center.is_center_qubit = True
  
      # Measure the center qubit
      # if not q_center.measured:
      #   self.add_MR(q_center)
    except:
      # print("center qubit not found")
      ...

    # Add errors to model imperfect resource states
    # self.add_X_error(0.5, positions[1])

    # Return the qubits at the positions in the block; regardless of whether they were created in this function call or earlier when creating another block.
    return [lat.get_qubit_by_pos(pos) for pos in positions if lat.get_qubit_by_pos(pos) != -1]