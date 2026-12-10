from collections import defaultdict


def parse_between(line):
  b, suffix = line.split('is between')
  b = b.strip()
  a,c = sorted([r_id.strip() for r_id in suffix.split('and')])
  return (a,b,c)

def parse_location(line):
  c_id_str, c_str = line.split('is at')
  c_id = c_id_str.strip()
  coordinates = tuple(float(c) for c in c_str.strip().split(','))
  return [c_id, coordinates]

def parse_relative(line):
  c_id, suffix = line.split('is')
  c_id = c_id.strip()
  coordinates_str, relative_id = suffix.split('from')
  relative_id = relative_id.strip()
  coordinates = tuple(int(c) for c in coordinates_str.split(','))
  return [c_id, relative_id, coordinates]

locations = {}
for line in open('files/input_7_position.txt').readlines():
  id, coordinates = parse_location(line.strip())
  locations[id] = coordinates

sequences = []
for line in open('files/input_7_between.txt').readlines():
  seq = parse_between(line.strip())
  sequences.append(seq)

relative = defaultdict(dict)
for line in open('files/input_7_relative.txt').readlines():
  id1, id2, c = parse_relative(line.strip())
  relative[id2][id1] = c

# print(relative)
# print(sequences)
mid_sequences = []
loc = locations.keys()
for seq in sequences:
  if seq[1] in loc:
    mid_sequences.append(seq)

f = open('files/input_7_position.txt', 'a')
l = len(mid_sequences)
for s1 in sequences:
  for s2 in mid_sequences:
    a,b,c = s1
    x,y,z = s2
    if s1 == s2 or b in locations:
      continue
    
    if x in relative[a] and z in relative[c]:
      point = tuple([(m+n) / 2 for m,n in zip(relative[a][x], relative[c][z])])
      locations[b] = point
      f.write(f'{b} is at {point[0]},{point[1]}\n')
    if z in relative[a] and x in relative[c]:
      point = tuple([(m+n) / 2 for m,n in zip(relative[a][z], relative[c][x])])
      locations[b] = point
      f.write(f'{b} is at {point[0]},{point[1]}\n')  
