def neighbourhood(pos):
  n1 = [pos[0]+1, pos[1]]
  n2 = [pos[0]-1, pos[1]]
  n3 = [pos[0], pos[1]+1]
  n4 = [pos[0], pos[1]-1]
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

def pairs_to_paths(pairs):
  return [pair_to_path(pair[0], pair[1]) for pair in pairs]

def X_logical_error(circ, X_paths, actual_X_errors):
  # loop over all paths
  for path in X_paths:
    # loop over actual errors
    for e in actual_X_errors:
      # if error in path then we see it and no logical error
      if e in path: return False
      else: path.append(e)
    # now we have a path with all errors appended
    print("extended X path", path)
    # does this proper path have two points at either Z edge?
    edge_points = 0
    for point in path:
      if point[1] == 0 or point[1] == circ.lattice.h-1:
        edge_points += 1
    # if yes then logical error
    if edge_points == 2: return True
    # no logical error from this path
    # check the next path
  # no paths result in a logical error
  return False

def Z_logical_error(circ, Z_paths, actual_Z_errors):
  # loop over all paths
  for path in Z_paths:
    for error in actual_Z_errors:
      if error in path: return False
      else: path.append(error)
    edge_points = 0
    print("extended Z path", path)
    for point in path:
      if point[0] == 0 or point[0] == circ.lattice.w-1:
        edge_points += 1
    if edge_points == 2: return True
  return False

def already_paired(anyon, pairs):
  for pair in pairs:
    if anyon in pair: return True
  return False

# X anyon or Z anyon
# follows from surface orientation
def anyon_type(anyon):
  if anyon[0] % 2 == 0 and anyon[1] % 2 == 1:
    return "Xsyndrome" # X anyons are on even columns. Pair left right edges with Z
  elif anyon[0] % 2 == 1 and anyon[1] % 2 == 0:
    return "Zsyndrome"
  else: return False

def virtual_of(circ, anyon):
  w = circ.lattice.w
  h = circ.lattice.h
  if anyon_type(anyon) == "Xsyndrome":
    return [anyon[0], 0] if anyon[1] < h/2 else [anyon[0], h-1] # double check the condition
  elif anyon_type(anyon) == "Zsyndrome":
    return [0, anyon[1]] if anyon[1] < w/2 else [w-1, anyon[1]]
  else: return False

# takes a list of positions and returns pairs
def pair_anyons(circ, anyons):
  pairs = []
  # pair each anyon with the nearest anyon
  for anyon in anyons:
    if already_paired(anyon, pairs): continue
    closest_anyon = virtual_of(circ, anyon)
    others = [a for a in anyons if a != anyon]
    for i in range(len(anyons)-1):
      if Manhattan_dist(anyon, others[i]) < Manhattan_dist(anyon, closest_anyon):
        closest_anyon = others[i]
    pairs.append([anyon, closest_anyon])
  return pairs

# choose pairs according to the sum of the weights
# not the weight of each anyon
def pair_anyons_properly(anyons):
  ...