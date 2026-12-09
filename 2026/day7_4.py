from collections import defaultdict
from math import lcm
import sys

from common.decorator import timer

class Point:
  def __init__(self, position):
    self.x, self.y = position

  def add_point(self, point):
    return Point([self.x + point.x, self.y + point.y])

  def subtract_point(self, point):
    return self.add_point(point.reverse())

  def reverse(self):
    return Point([-self.x, -self.y])

  def get_between(self, point):
    return Point([(self.x + point.x) / 2, (self.y + point.y) / 2])

  def get_extended(self, point):
    return Point([point.x * 2 - self.x, point.y * 2 - self.y])

  def __repr__(self):
    return str((self.x, self.y))
  
class Graph:
  def __init__(self, id):
    self.id = id
    self.points = {id: Point([0,0])}
    self.sequences = set()

  def merge(self, merge_graph, origin_location):
    for point in merge_graph.points:
      self.points[point] = merge_graph.points[point].add_point(origin_location)

  def add_sequence(self, seq):
    self.sequences.add(seq)

# class Sequence:
#   def __init__(self, seq):
#     self.a, self.b, self.c = seq

class Solution:
  def __init__(self, filename):
    self.filename = filename
    self.locations = {}
    self.relative = {}
    self.sequences = set()
    self.graphs = {}
    self.graphs['0'] = Graph('0')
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
    if c_id not in self.graphs:
      self.graphs[c_id] = Graph(c_id)
    self.merge_graphs('0', c_id, Point(coordinates))

  def parse_relative(self, line):
    to_id, suffix = line.split('is')
    to_id = to_id.strip()
    coordinates_str, from_id = suffix.split('from')
    from_id = from_id.strip()
    coordinates = tuple(int(c) for c in coordinates_str.split(','))
    key = (from_id, to_id)
    self.relative[key] = coordinates
    for id in key:
      if id not in self.graphs:
        self.graphs[id] = Graph(id)
    self.merge_graphs(from_id, to_id, Point(coordinates))

  def parse_between(self, line):
    b, suffix = line.split('is between')
    b = b.strip()
    a,c = sorted([r_id.strip() for r_id in suffix.split('and')])
    seq = (a,b,c)
    self.sequences.add(seq)
    for id in seq:
      if id not in self.graphs:
        self.graphs[id] = Graph(id)
      self.graphs[id].add_sequence(seq)

  def merge_graphs(self, id1, id2, point):
    if self.graphs[id1].id == self.graphs[id2].id:
      return
    
    if self.graphs[id2].id == '0':
      id1, id2 = id2, id1
      point = point.reverse()

    graph_base = self.graphs[id1]
    merge_graph = self.graphs[id2]
    sequences = graph_base.sequences & merge_graph.sequences

    point = point.add_point(graph_base.points[id1])
    graph_base.merge(merge_graph, point)

    self.graphs[merge_graph.id] = graph_base
    for id in merge_graph.points:
      self.graphs[id] = graph_base

    for seq in sequences:
      self.process_sequence(seq)

  def process_all_sequence(self):
    count = 1
    while count > 0:
      print('iterating')
      count = 0
      for seq in self.sequences:
        count += self.process_sequence(seq)

  def process_sequence(self, sequence):
    # print('processing', sequence)
    ids = [self.graphs[x].id for x in sequence]
    a,b,c = sequence
    if len(set(ids)) == 2:
      if ids[0] == ids[2]:
        point = self.graphs[a].points[a].get_between(self.graphs[c].points[c])
        self.merge_graphs(self.graphs[a].id, b, point)
      elif ids[0] == ids[1]:
        point = self.graphs[a].points[a].get_extended(self.graphs[b].points[b])
        self.merge_graphs(self.graphs[a].id, c, point)
      elif ids[1] == ids[2]:
        point = self.graphs[c].points[c].get_extended(self.graphs[b].points[b])
        self.merge_graphs(self.graphs[c].id, a, point)
      return 1
    return 0

  def merge_sequences(self, seq_1, seq_2):
    overlap = self.get_overlapping_idx(seq_1, seq_2)
    if len(overlap) != 2:
      return

    for p in overlap:
      if 1 in p and p != (1,1):
        return

    points_1 = [self.graphs[id].points[id] for id in seq_1]
    points_2 = [self.graphs[id].points[id] for id in seq_2]

    missing = tuple([list(set([0,1,2]) - set(o[0] for o in overlap))[0], list(set([0,1,2]) - set(o[1] for o in overlap))[0]])
    missing_ids = [seq_1[missing[0]], seq_2[missing[1]]]
    
    if (1,1) in overlap:
      end_overlap = [o for o in overlap if o != (1,1)][0]
      mid_point = points_1[1].subtract_point(points_2[1])
      end_point = points_1[end_overlap[0]].subtract_point(points_2[end_overlap[1]])
      point = end_point.get_extended(mid_point)
      self.graphs[missing_ids[0]].merge(self.graphs[missing_ids[1]], point)
    else:
      for a,b in overlap:
        points = [points_1[a].subtract_point(points_2[b]) for a,b in overlap]
        point = points[0].get_between(points[1])
        self.graphs[missing_ids[0]].merge(self.graphs[missing_ids[1]], point)



  def get_sequence_ids(self, seq):
    return (self.graphs[id] for id in seq)

  def get_overlapping_idx(self, seq_1, seq_2):
    ids_1 = [self.graphs[id].id for id in seq_1]
    ids_2 = [self.graphs[id].id for id in seq_2]
    overlap = []
    for idx_1, id_1 in enumerate(ids_1):
      for idx_2, id_2 in enumerate(ids_2):
        if id_1 == id_2:
          overlap.append((idx_1, idx_2))
    if len(overlap) == 2:
      print(seq_1, seq_2, ids_1, ids_2, overlap)
    return overlap

  @timer
  def find_shovel(self):
    self.process_all_sequence()

    l = len(self.sequences)
    s_list = list(self.sequences)
    for _ in range(10):
      for i in range(l):
        for j in range(i):
          seq_1, seq_2 = s_list[i], s_list[j]
          self.merge_sequences(seq_1, seq_2)

    self.process_all_sequence()

    # print(self.get_overlapping_idx(('BGHDK', 'DGVVCQ', '0'), ('BGHDK', 'DGVVCQ', 'PTVJTN')))

    # for seq in self.sequences:
      # print([self.graphs[id].id for id in seq])
    
    print(self.graphs['X'].points)
    
    # seen_ids = set()
    # for key in self.graphs:
    #   id = self.graphs[key].id
    #   if id not in seen_ids:
    #     print(len(self.graphs[key].points))
    #   seen_ids.add(id)
    # print(self.graphs['0'].points['CS'].x)
    # print(self.relative[('FKKS', 'WDPM')])
    # v = 'HTDJ'
    # print(self.dependencies[v])
    # print(self.relative[v])
    # for seq in self.sequences:
    #   if v in seq:
    #     print(seq)
    # print(v in self.locations)
    
    # JJGW, QMF, 
    # FS, DDHK
    # NNGF, VHRKQ
    # DPFF, TJNR
    return None
if __name__ == "__main__":
  Solution(sys.argv[1]).find_shovel()