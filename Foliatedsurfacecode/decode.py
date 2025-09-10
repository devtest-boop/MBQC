def neighbourhood(pos):
  n1 = [pos[0]+1, pos[1], pos[2]]
  n2 = [pos[0]-1, pos[1], pos[2]]
  n3 = [pos[0], pos[1]+1, pos[2]]
  n4 = [pos[0], pos[1]-1, pos[2]]
  return [n1, n2, n3, n4]

# Manhattan distance between two positions
def Manhattan_dist(pos1, pos2):
  x_dist = pos1[0] - pos2[0]
  y_dist = pos1[1] - pos2[1]
  return abs(x_dist) + abs(y_dist)

def pair_to_path(pos1, pos2):
  # Start from one of the positions in the pair
  path = [pos1]
  while path[-1] != pos2:
    min_pos = path[-1]
    for pos in neighbourhood(min_pos):
      if Manhattan_dist(pos, pos2) < Manhattan_dist(min_pos, pos2):
        min_pos = pos
    path += [min_pos]
  return path

def weight(path): return len(path)

def pairs_to_paths(pairs):
  return [pair_to_path(pair[0], pair[1]) for pair in pairs]

def path_to_edge_x(circ, edge_x_anyon):
  if edge_x_anyon[0] == 0 or edge_x_anyon[0] == circ.lattice.l-1:
    corner_pos_x = edge_x_anyon[0]
  if edge_x_anyon[1] == 1:
    corner_pos_y = 0
  elif edge_x_anyon[1] == circ.lattice.w-2:
    corner_pos_y = circ.lattice.w - 1
  return [ edge_x_anyon, [corner_pos_x, corner_pos_y] ]

# then do the same thing for edge_z_anyons
def path_to_edge_z(circ, edge_z_anyon):
  if edge_z_anyon[1] == circ.lattice.w-1 or edge_z_anyon[1] == 0:
    corner_pos_y = edge_z_anyon[1]
  if edge_z_anyon[0] == 1:
    corner_pos_x = 0
  elif edge_z_anyon[0] == circ.lattice.l-2:
    corner_pos_x = circ.lattice.l-1
  return [ edge_z_anyon, [corner_pos_x, corner_pos_y] ]

def X_logical_error(circ, X_paths, actual_X_errors):
  # loop over all paths
  # print("X paths", X_paths)
  for path in X_paths:
    # print("x path         ", path)
    # loop over actual errors
    for error in actual_X_errors:
      # if error in path
      if error in path:
        # then we see it and no logical error
        return False
      else:
        # if not add it
        # print("appending error to x path", error)
        # print("also actual X errors are", actual_X_errors)
        path.append(error)
    # now we have a path with all errors appended
    print("extended X path", path)
    # does this proper path have two points at either Z edge?
    edge_points = 0
    for point in path:
      # print("point in extended X path", point)
      # if len(point) == 0: pass
      if point[1] == 0 or point[1] == circ.lattice.w-1:
        edge_points += 1
    # if yes then logical error
    if edge_points == 2: return True
    # else no logical error from this path
    # check the next path
  # no paths result in a logical error
  return False

def Z_logical_error(circ, Z_paths, actual_Z_errors):
  # loop over all paths
  for path in Z_paths:
    # print("z path", path)
    # loop over actual errors
    for error in actual_Z_errors:
      if error in path:
        # then we see it and no logical error
        return False
      else:
        # if not add it
        path.append(error)
    # now we have a path with all errors appended
    # does this proper path have two points at either X edge?
    edge_points = 0
    print("extended Z path", path)
    for point in path:
      # print("point in extended Z path", point)
      # if len(point) == 0: pass
      if point[0] == 0 or point[0] == circ.lattice.l-1:
        edge_points += 1
    # if yes then logical error
    if edge_points == 2: return True
    # else no logical error from this path
    # check the next path
  # no paths result in a logical error
  return False