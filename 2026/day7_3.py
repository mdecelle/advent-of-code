from collections import defaultdict
from math import lcm
import sys

from common.decorator import timer

class FindingFunction:
  def __init__(self, func):
    self.func = func

  def apply(self, position, existing_locations):
    return self.func(position, existing_locations)


class RelativeFindingFunc(FindingFunction):
  def __init__(self, id, relative_position):
    super().__init__(self.set_relative(id, relative_position))

  def set_relative(self, id, relative_position):
    def func(position, existing_locations):
      if id not in existing_locations:
        existing_locations[id] = tuple(p+r for p,r in zip(position, relative_position))
        return id
      return None
    return func

class BetweenFindingFunc(FindingFunction):
  def __init__(self, id1, id2):
    super().__init__(self.set_between(id1, id2))

  def set_between(self, id1, id2):
    def func(position, existing_locations):
      if id1 in existing_locations and id2 not in existing_locations:
        start_loc = existing_locations[id1]
        set_id = id2
      elif id1 not in existing_locations and id2 in existing_locations:
        start_loc = existing_locations[id2]
        set_id = id1
      else:
        return None
      existing_locations[set_id] = tuple((y*2 - x) for x,y in zip(position,start_loc))
      return set_id
    return func

class DoubleFindingFunc(FindingFunction):
  def __init__(self, id1, id2):
    super().__init__(self.set_double(id1, id2))

  def set_double(self, id1, id2):
    def func(position, existing_locations):
      if id1 in existing_locations and id2 not in existing_locations:
        position_2 = existing_locations[id1]
        existing_locations[id2] = tuple(((x+y) / 2) for x,y in zip(position,position_2))
        return id2
      elif id1 not in existing_locations and id2 in existing_locations:
        start_loc = existing_locations[id2]
        existing_locations[id1] = tuple((y*2 - x) for x,y in zip(start_loc,position))
        return id1
      else:
        return None
    return func

class Solution:
  def __init__(self, filename):
    self.filename = filename
    self.locations = {}
    self.dependencies = defaultdict(list)
    self.found_locations = []
    self.sequences = set()
    self.pairs = defaultdict(list)
    self.ids = set()
    self.relative = defaultdict(list)
    self.parse_file()

  def parse_file(self):
    f = open(self.filename)
    for line in f.readlines():
      l = line.strip()
      if 'is at' in l:
        self.parse_location(l)
      elif 'between' in l:
        self.parse_between(l)
      else:
        self.parse_relative(l)

  def parse_location(self, line):
    c_id_str, c_str = line.split('is at')
    c_id = c_id_str.strip()
    print(line)
    coordinates = tuple(float(c) for c in c_str.strip().split(','))
    self.locations[c_id] = coordinates
    self.found_locations.append(c_id)
    self.ids.add(c_id)

  def parse_relative(self, line):
    c_id, suffix = line.split('is')
    c_id = c_id.strip()
    coordinates_str, relative_id = suffix.split('from')
    relative_id = relative_id.strip()
    coordinates = tuple(int(c) for c in coordinates_str.split(','))
    self.dependencies[relative_id].append(RelativeFindingFunc(c_id, coordinates))
    self.dependencies[c_id].append(RelativeFindingFunc(relative_id, (-coordinates[0], -coordinates[1])))
    self.relative[relative_id].append(c_id)
    self.relative[c_id].append(relative_id)
    self.ids.add(relative_id)
    self.ids.add(c_id)


  def parse_between(self, line):
    b, suffix = line.split('is between')
    b = b.strip()
    a,c = sorted([r_id.strip() for r_id in suffix.split('and')])
    seq = (a,b,c)
    pairs = [tuple(sorted([seq[i],seq[j]])) for i in range(3) for j in range(i+1, 3)]
    for p in pairs:
      if p in self.pairs:
        for s in self.pairs[p]:
          self.match_sequences(s,seq)
          print(s,seq)
      self.pairs[p].append(seq)

    self.dependencies[b].append(BetweenFindingFunc(a,c))
    self.dependencies[a].append(DoubleFindingFunc(c,b))
    self.dependencies[c].append(DoubleFindingFunc(a,b))
    self.sequences.add(seq)
    self.ids.add(a)
    self.ids.add(b)
    self.ids.add(c)

  def match_sequences(self, seq1, seq2):
    a,b,c = seq1
    x,y,z = seq2
    if b == y:
      end_1 = [a,c]
      end_2 = [x,z]
      for i in range(2):
        for j in range(2):
          if end_1[i] == end_2[j]:
            p_1 = end_1[(i+1) % 2]
            p_2 = end_2[(j+1) % 2]
            print('marking same', p_1, p_2)
            self.mark_same(p_1, p_2)
    else:
      print('marking same', b, y)
      self.mark_same(b,y)      

  def mark_same(self, id_1, id_2):
    self.dependencies[id_1].append(RelativeFindingFunc(id_2, (0,0)))
    self.dependencies[id_2].append(RelativeFindingFunc(id_1, (0,0)))

  def find_new_locations(self, id):
    position = self.locations[id]
    for func in self.dependencies[id]:
      if (added_id := func.apply(position, self.locations)) is not None:
        # print('found location')
        self.found_locations.append(added_id)

  @timer
  def find_shovel(self):
    while self.found_locations:
      self.find_new_locations(self.found_locations.pop())
    for id in self.locations:
      loc = self.locations[id]
      print(f'{id} is at {int(loc[0])},{int(loc[1])}')
    # v = 'HTDJ'
    # print(self.dependencies[v])
    # print(self.relative[v])
    # for seq in self.sequences:
    #   if v in seq:
    #     print(seq)
    # print(v in self.locations)
    
    return self.locations['X']
    # JJGW, QMF, 
    # FS, DDHK
    # NNGF, VHRKQ
    # DPFF, TJNR
if __name__ == "__main__":
  Solution(sys.argv[1]).find_shovel()