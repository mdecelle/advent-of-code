def parse_between(line):
  b, suffix = line.split('is between')
  b = b.strip()
  a,c = sorted([r_id.strip() for r_id in suffix.split('and')])
  return (a,b,c)

def parse_location(line):
  c_id_str, c_str = line.split('is at')
  c_id = c_id_str.strip()
  print(line)
  coordinates = tuple(float(c) for c in c_str.strip().split(','))
  return [c_id, coordinates]

locations = {}
for line in open('files/input_7_position.txt').readlines():
  id, coordinates = parse_location(line.strip())
  locations[id] = coordinates

f = open('files/input_7_position.txt', 'a')
lines = set()
for line in open('files/input_7_between.txt').readlines():
  print(line.strip())
  a,b,c = parse_between(line.strip())
  if a in locations and b in locations and c in locations:
    a_p, b_p, c_p = locations[a], locations[b], locations[c]
    if (a_p[0] + c_p[0]) / 2 != b_p[0] or (a_p[1] + c_p[1]) / 2 != b_p[1]:
      print('error')
    continue
  if a in locations and c in locations:
    point = [(x+y) / 2 for x,y in zip(locations[a], locations[c])]
    f.write(f'{b} is at {point[0]},{point[1]}\n')
  if a in locations and b in locations:
    point = [y*2 - x for x,y in zip(locations[a], locations[b])]
    f.write(f'{c} is at {point[0]},{point[1]}\n')
  if c in locations and b in locations:
    point = [y*2 - x for x,y in zip(locations[c], locations[b])]
    f.write(f'{a} is at {point[0]},{point[1]}\n')
  lines.add(line)
open('files/input_7_between.txt', '+w').writelines(lines)
  
  
