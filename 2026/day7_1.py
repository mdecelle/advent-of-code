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
    self.relative_locations = {}
    self.between = {}
    self.double = {}
    self.visited = set()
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
    coordinates = tuple(int(c) for c in c_str.strip().split(','))
    self.locations[c_id] = coordinates
    self.found_locations.append(c_id)

  def parse_relative(self, line):
    c_id, suffix = line.split('is')
    c_id = c_id.strip()
    coordinates_str, relative_id = suffix.split('from')
    relative_id = relative_id.strip()
    coordinates = tuple(int(c) for c in coordinates_str.split(','))
    self.dependencies[relative_id].append(RelativeFindingFunc(c_id, coordinates))
    self.dependencies[c_id].append(RelativeFindingFunc(relative_id, (-coordinates[0], -coordinates[1])))

  def parse_between(self, line):
    c_id, suffix = line.split('is between')
    c_id = c_id.strip()
    r1,r2 = tuple(r_id.strip() for r_id in suffix.split('and'))
    self.dependencies[c_id].append(BetweenFindingFunc(r1,r2))
    self.dependencies[r1].append(DoubleFindingFunc(r2,c_id))
    self.dependencies[r2].append(DoubleFindingFunc(r1,c_id))

  def find_new_locations(self, id):
    position = self.locations[id]
    for func in self.dependencies[id]:
      if (added_id := func.apply(position, self.locations)) is not None:
        self.found_locations.append(added_id)

  @timer
  def find_shovel(self):
    while self.found_locations:
      self.find_new_locations(self.found_locations.pop())
    return self.locations['SHOVEL']

if __name__ == "__main__":
  Solution(sys.argv[1]).find_shovel()