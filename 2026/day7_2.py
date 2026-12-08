from collections import defaultdict
from math import lcm
import sys

from common.decorator import timer

class Chain:
  def __init__(self, id):
    self.id = id
    self.points = set()
    self.sequences = []

  def add_sequence(self, seq):
    self.sequences.append(seq)
    self.points |= set(seq)

  def merge(self, chain):
    for seq in chain.sequences:
      self.add_sequence(seq)

class Solution:
  def __init__(self, filename):
    print('initing')
    self.filename = filename
    self.locations = {}
    self.found_locations = []
    self.relative_locations = defaultdict(list)
    self.chain_id = 0
    self.chains = set()
    self.chain_lookup = []
    self.point_chains = defaultdict(set)
    self.seq = []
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
    self.relative_locations[relative_id].append((c_id, coordinates))
    self.relative_locations[c_id].append((relative_id, (-coordinates[0], -coordinates[1])))

  def parse_between(self, line):
    b, suffix = line.split('is between')
    b = b.strip()
    a,c = sorted([r_id.strip() for r_id in suffix.split('and')])
    seq = (a,b,c)
    sets = [self.point_chains[p] for p in seq]
    merged = False
    for i in range(3):
      for j in range(i+1, 3):
        if len((interset_set := sets[i] & sets[j])) > 0:
          merged = True
          base_chain = self.chains[interset_set.pop()]
          base_chain.add_seq(seq)
          for chain in interset_set:
            base_chain.merge(self.chains[chain])
            for p in list(chain.points):
              self.point_chains[p].discard(chain.id)
            self.chains.remove(chain.id)
    if not merged:
      chain = Chain(self.chain_id)
      self.chains.add(self.chain_id)
      self.chain_lookup.append(chain)
      self.chain_id += 1
      chain.add_sequence(seq)
    self.seq.append(seq)
      
    
  def find_new_locations(self, id):
    pass
    # position = self.locations[id]
    # for func in self.dependencies[id]:
    #   if (added_id := func.apply(position, self.locations)) is not None:
    #     print('found', added_id)
    #     self.found_locations.append(added_id)

  @timer
  def find_x(self):
    for i in range(len(self.seq)):
      for j in range(i+1, len(self.seq)):
        merge_set = set(self.seq[i]) & set(self.seq[j])
        if len(merge_set) > 1:
          a,b,c = self.seq[i]
          x,y,z = self.seq[j]
          if a == x and c == z:
            continue
          if b == y:
            continue
          print(self.seq[i], self.seq[j])
    # for chain_id in self.chains:
    #   print(self.chain_lookup[chain_id].points)
    # while self.found_locations:
    #   self.find_new_locations(self.found_locations.pop())
    # self.found_locations = list(self.locations)
    # print('SECOND_PASS')
    # print(self.dependencies['X'])
    # while self.found_locations:
    #   self.find_new_locations(self.found_locations.pop())
    # return self.locations['X']

if __name__ == "__main__":
  Solution(sys.argv[1]).find_x()