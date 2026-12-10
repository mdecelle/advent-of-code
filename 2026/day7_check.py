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

relative = {}
for line in open('files/input_7_relative.txt').readlines():
  id1, id2, c = parse_relative(line.strip())
  relative[tuple(sorted([id1,id2]))] = c

# for seq in sequences:
#   for rel in relative:
#     if len(set(seq) & set(rel)) == 1:
#       print(seq, rel)

# for seq in sequences:
#   if len(set(seq) & locations.keys()) == 2:
#     print(seq)

has_anchor = []
for seq in sequences:
  if len(set(seq) & locations.keys()) > 0:
    has_anchor.append(seq)

l = len(has_anchor)
overlap = []
for i in range(l):
  for j in range(i+1,l):
    seq1 = has_anchor[i]
    seq2 = has_anchor[j]
    if len(set(seq1) & set(seq2)) > 0:
      overlap.append([seq1,seq2])

for seq1, seq2 in overlap:
  s1 = set(seq1)
  s2 = set(seq2)
  overlap = s1 & s2
  s1 = s1 - overlap
  s2 = s2 - overlap
  s1 -= locations.keys()
  s2 -= locations.keys()
  rel = tuple(sorted(list(s1) + list(s2)))
  print(rel)
  if rel in relative:
    print(seq1, seq2)
  

      