def draw_surface(circ):
  graph = ""
  for y in range(circ.lattice.h):
    for x in range(circ.lattice.w):
      q = circ.lattice.get_qubit_by_pos([x,y])
      if(q.type == "Xsyndrome"): graph += "Ⓧ"
      elif(q.type == "Zsyndrome"): graph += "Ⓩ"
      elif(q.type == ""): graph += "o"
      else: graph += " "
      graph += "  "
    graph += "\n"
  print(graph)
  print("No. of rounds:", circ.rounds)
  print()

# def emojify(list):
#   res = ""
#   for num in list:
#     if num == 0: res += "😇" # 😇👌
#     else: res += "⚡" # 🤪❗⚡🪲🤸 👻👾🚨🔃
#   return res

# def draw_syndrome_graph(circ, syndrome_outcomes, detector_outcomes):
#   graph = ""
#   for x in range(circ.lattice.w):
#     for y in range(circ.lattice.h):
#       q = circ.lattice.get_qubit_by_pos([x,y])
#       if(q in circ.X_syndrome_qubits):
#         outcome_flipped = 0
#         if outcome_flipped: graph += "●"
#         else: graph += "Ⓧ"
#       elif(q in circ.Z_syndrome_qubits): 
#         if outcome_flipped: graph += "●"
#         else: graph += "Ⓩ"
#       elif(q in circ.data_qubits): graph += "o"
#       else: graph += " "
#       graph += "  "
#     graph += "\n"
#   print(graph)
#   print("No. of code rounds:", circ.code_rounds)
#   print()