from collections import defaultdict
from math import lcm
import sys
from typing import Dict, Set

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
  graph_lookup: Dict[str, Graph]= {}

  def merge_graphs(id1, id2, offset):
      if Graph.graph_lookup[id1].id == Graph.graph_lookup[id2].id:
        return
      
      print('merging graphs', id1, id2, offset)      
      if Graph.graph_lookup[id2].id == '0':
        id1, id2 = id2, id1
        offset = offset.reverse()
  
      graph_base = Graph.graph_lookup[id1]
      merge_graph = Graph.graph_lookup[id2]
  
      offset = offset.add_point(graph_base.points[id1]).subtract_point(merge_graph.points[id2])
      graph_base.merge(merge_graph, offset)
      print(graph_base.points)
      Sequence.apply_merge(merge_graph.id)

  def __init__(self, id):
    self.id = id
    Graph.graph_lookup[id] = self
    self.points = {id: Point([0,0])}
    self.sequences = set()

  def merge(self, merge_graph, offset):
    for point in merge_graph.points:
      self.points[point] = merge_graph.points[point].add_point(offset)
      Graph.graph_lookup[point] = self

class Sequence:
  seq_id = 0
  sequence_lookup: Dict[str, Set[int]] = defaultdict(set)
  sequences: Dict[int, Sequence] = {}
  mid_pairs = {}
  end_pairs = {}

  def apply_merge(id: str):
    for seq_id in list(Sequence.sequence_lookup[id]):
      print('updating sequence graph', seq_id)
      Sequence.sequences[seq_id].update_graphs()
  
  def __init__(self, seq):
    self.id = Sequence.seq_id
    print('creating sequence', self.id)
    Sequence.sequences[self.id] = self

    Sequence.seq_id += 1
    self.seq = seq
    self.seq_graph = seq
    self.mid_pairs = []
    self.end_pair = None
    self.deleted = False

    self.update_graphs()

  def update_graphs(self):
    for id in self.seq_graph:
      Sequence.sequence_lookup[id].discard(self.id)

    self.seq_graph = tuple([Graph.graph_lookup[p].id for p in self.seq])
    for id in self.seq_graph:
      Sequence.sequence_lookup[id].add(self.id)
    
    a,b,c = self.seq_graph
    if a > c:
      c,a = a,c
      self.seq = tuple(self.seq[::-1])
      self.seq_graph = tuple(self.seq_graph[::-1])

    if a == b == c:
      return
    
    if a == b:
      self.merge_mid_pair((self.seq[0],self.seq[1]), self.seq[2])
    elif b == c:
      self.merge_mid_pair((self.seq[2],self.seq[1]), self.seq[0])
    elif a == c:
      self.merge_end_pair()

    self.mid_pairs = [(a,b),(c,b)]
    self.end_pair = (a,c)

    for p in self.mid_pairs:
      if p in Sequence.mid_pairs and Sequence.mid_pairs[p] != self.id:
        self.combine_mid_pair(p)
      else:
        Sequence.mid_pairs[p] = self.id
    if self.end_pair in Sequence.end_pairs and Sequence.end_pairs[self.end_pair] != self.id:
      self.combine_end_pair()
    else:
      Sequence.end_pairs[self.end_pair] = self.id
    
    # if self.id == 179:
    #   print('updating 179', self.seq_graph)
    #   print(Sequence.end_pairs)

  def merge_mid_pair(self, pair, c):
    print('merging mid pair')
    a,b = pair
    pair_graph = Graph.graph_lookup[a]
    point = pair_graph.points[a].get_extended(pair_graph.points[b])
    Graph.merge_graphs(pair_graph.id, c, point)

  def merge_end_pair(self):
    print('merging end pair', self.seq, self.seq_graph)
    a,b,c = self.seq
    pair_graph = Graph.graph_lookup[a]
    point = pair_graph.points[a].get_between(pair_graph.points[c])
    print(pair_graph.points[a], pair_graph.points[c], point)
    Graph.merge_graphs(pair_graph.id, b, point)

  def combine_mid_pair(self, pair):
    sequence = Sequence.sequences[Sequence.mid_pairs[pair]]
    print('combine mid pair', self.seq, sequence.seq, self.seq_graph, sequence.seq_graph)
    a1,b1,c1 = self.seq
    if self.seq_graph[0] == sequence.seq_graph[0] or self.seq_graph[2] == sequence.seq_graph[2]:
      a2,b2,c2 = sequence.seq
    else:
      a2,b2,c2 = sequence.seq[::-1]

    for id in [a1,a2,b1,b2,c1,c2]:
      print(id, Graph.graph_lookup[id].points[id])
    b_point = Graph.graph_lookup[b1].points[b1].subtract_point(Graph.graph_lookup[b2].points[b2])
    if a1 == pair[0]:
      a_point = Graph.graph_lookup[a1].points[a1].subtract_point(Graph.graph_lookup[a2].points[a2])
      c_offset = a_point.get_extended(b_point)
      print('c', c_offset)
      Graph.merge_graphs(c2, c1, c_offset)
    else:
      c_point = Graph.graph_lookup[c1].points[c1].subtract_point(Graph.graph_lookup[c2].points[c2])
      a_offset = c_point.get_extended(b_point)
      print('a', a1, a2, a_offset, b_point, c_point)
      Graph.merge_graphs(a2, a1, a_offset)

  def combine_end_pair(self):
    print('combine end pair')
    sequence = Sequence.sequences[Sequence.end_pairs[self.end_pair]]
    a1,b1,c1 = self.seq
    a2,b2,c2 = sequence.seq
    a_point = Graph.graph_lookup[a1].points[a1].subtract_point(Graph.graph_lookup[a2].points[a2])
    c_point = Graph.graph_lookup[c1].points[c1].subtract_point(Graph.graph_lookup[c2].points[c2])
    b_offset = a_point.get_between(c_point)
    print('b', b1, b2, b_offset)
    Graph.merge_graphs(b2, b1, b_offset)
    print(Graph.graph_lookup['C'].points)

  def __repr__(self):
    return f'{self.id}: {str(self.seq)}'

class Solution:
  def __init__(self, filename):
    self.filename = filename
    self.locations = {}
    self.relative = {}
    self.sequences = set()
    Graph('0')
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
    if c_id not in Graph.graph_lookup:
      Graph(c_id)
    Graph.merge_graphs('0', c_id, Point(coordinates))

  def parse_relative(self, line):
    to_id, suffix = line.split('is')
    to_id = to_id.strip()
    coordinates_str, from_id = suffix.split('from')
    from_id = from_id.strip()
    coordinates = tuple(int(c) for c in coordinates_str.split(','))
    key = (from_id, to_id)
    self.relative[key] = coordinates
    for id in key:
      if id not in Graph.graph_lookup:
        Graph(id)
    Graph.merge_graphs(from_id, to_id, Point(coordinates))

  def parse_between(self, line):
    b, suffix = line.split('is between')
    b = b.strip()
    a,c = sorted([r_id.strip() for r_id in suffix.split('and')])
    seq = (a,b,c)
    self.sequences.add(seq)
    for id in seq:
      if id not in Graph.graph_lookup:
        Graph(id)
    Sequence(seq)

  @timer
  def find_shovel(self):
    print(Graph.graph_lookup['X'].points['X'])
    return None
if __name__ == "__main__":
  Solution(sys.argv[1]).find_shovel()