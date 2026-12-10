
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

lines = set()
for line in open('files/input_7_relative.txt').readlines():
  id1, id2, coordinates = parse_relative(line.strip())
  if coordinates == (0,0):
    print('dupe', id1, id2)
  if id1 in locations and id2 in locations:
    continue
  if id2 in locations:
    location = locations[id2]
    c = [c+l for l,c in zip(location, coordinates)]
    
  if id1 in locations:
    location = locations[id1]
    c = [c-l for l,c in zip(location, coordinates)]
  lines.add(line)
  
  
