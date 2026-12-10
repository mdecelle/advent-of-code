from collections import defaultdict


def parse_relative(line):
  c_id, suffix = line.split('is')
  c_id = c_id.strip()
  coordinates_str, relative_id = suffix.split('from')
  relative_id = relative_id.strip()
  coordinates = tuple(int(c) for c in coordinates_str.split(','))
  return [c_id, relative_id, coordinates]

lines = set()
# NTNSG is +185,-39 from MMJK
relative = defaultdict(dict)
for line in open('files/input_7_relative.txt').readlines():
  id1, id2, coordinates = parse_relative(line.strip())
  if id1 > id2:
    id1,id2 = id2,id1
  else:
    coordinates = [-c for c in coordinates]
  relative[id1][id2] = coordinates
  relative[id2][id1] = [-c for c in coordinates]

to_add = {}
for id1 in sorted(relative.keys()):
  for id2 in sorted(relative[id1].keys()):
    for id3 in sorted(relative[id2]):
      n1,n2 = sorted([id1,id3])
      c = [a+b for a,b in zip(relative[id1][id2], relative[id2][id3])]
      to_add[(n1,n2)] = c
      to_add[(n2,n1)] = [-p for p in c]
      
    for id3 in sorted(relative[id1]):
      if id3 != id2:
        n1,n2 = sorted([id2,id3])
        c = [b-a for a,b in zip(relative[id1][n1], relative[id1][n2])]

        to_add[(n1,n2)] = c
        to_add[(n2,n1)] = [-p for p in c]


for key in to_add:
  a,b = key
  relative[a][b] = to_add[key]

f = open('files/input_7_relative.txt', '+w')
for id1 in sorted(relative.keys()):
  for id2 in sorted(relative[id1].keys()):
    if id1 != id2:
      x,y = relative[id1][id2]
      f.write(f'{id2} is {x},{y} from {id1}\n')
  
