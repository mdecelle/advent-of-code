from collections import deque
import sys
from typing import Dict, List, Set, Tuple

from common.decorator import timer

class Point:
  adjacent = [(-1,0), (1,0), (0,-1), (0,1)]
  character_map = {(-1,0):{'|','F','7'}, (1,0): {'|','J','L'}, (0,-1): {'-','F','L'}, (0,1): {'-','7','J'}}

  points: Dict[Tuple[int,int], Point] = {}
  circuts = []
  m = 0
  n = 0

  def merge_circuts(id1, id2):
    if id1 > id2:
      id1, id2 = id2, id1
    Point.circuts[id2] = id1

  def __init__(self, location):
    self.location = location
    id = len(Point.circuts)
    self._circut_id = id
    Point.circuts.append(id)
    self.available_connections = set(self.get_adjacent())
    self.connections: Set[Tuple[int,int]] = set()
    Point.points[location] = self

  def get_circut_id(self):
    while Point.circuts[self._circut_id] != self._circut_id:
      self._circut_id = Point.circuts[self._circut_id]
      self.get_circut_id()
    return self._circut_id

  def connect(self, point: Point):
    if point.location not in self.connections:
      self.connections.add(point.location)
      self.available_connections.discard(point.location)
      Point.merge_circuts(self.get_circut_id(), point.get_circut_id())
      point.connect(self)
      if len(self.connections) == 2:
        self.available_connections = set()
        for adj in self.get_adjacent():
          Point.points[adj].available_connections.discard(self.location)
      else:
        self.check_available()

  def get_adjacent(self):
    adj = []
    for location in [tuple([a+b for a,b in zip(Point.adjacent[i], self.location)]) for i in range(4)]:
      i,j = location
      if 0 <= i < Point.m and 0 <= j < Point.n:
        adj.append(tuple(location))
    return adj

  def check_available(self):
    for connection in list(self.available_connections):
      if self.location not in Point.points[connection].available_connections:
        self.available_connections.discard(connection)
        
    if len(self.available_connections) + len(self.connections) == 2:
      for connection in list(self.available_connections):
        self.connect(Point.points[connection])
      return

    same_circut_connections = set()
    for connection in list(self.available_connections):
      point = Point.points[connection]
      if point.get_circut_id() == self.get_circut_id():
        same_circut_connections.add(connection)

    modified_available = self.available_connections - same_circut_connections
    if len(modified_available) + len(self.connections) == 2:
      for connection in list(modified_available):
        self.connect(Point.points[connection])

  def __repr__(self):
    if len(self.connections) == 2:
      points = []
      for connection in self.connections:
        points.append(tuple([a-b for a,b in zip(self.location, Point.points[connection].location)]))
      p1,p2 = points
      return (Point.character_map[p1] & Point.character_map[p2]).pop()
    if len(self.available_connections) == 0:
      return '#'
    return '.'
      

class Solution:
  processing_times = {'.':0, '#':0, '|':2, '-':3, 'F':5, '7':7, 'L':11, 'J':13}
  adjacent_map = {'|':[(1,0),(-1,0)], '-':[(0,1),(0,-1)], 'F':[(1,0),(0,1)], '7':[(1,0),(0,-1)], 'L':[(-1,0),(0,1)], 'J':[(-1,0),(0,-1)]}

  def __init__(self, filename):
    self.filename = filename
    self.parse_file()

  def parse_file(self):
    with open(self.filename) as f:
      grid = [[c for c in line.strip()] for line in f.readlines()]
    Point.m = len(grid)
    Point.n = len(grid[0])
    connections = []
    points_to_process = []
    for i, row in enumerate(grid):
      for j, c in enumerate(row):
        point = Point((i,j))
        if c == '#':
          point.available_connections = set()
        elif c != '.':
          connections.append(tuple([point, c]))
        else:
          points_to_process.append(point)
    
    self.process_connections(connections)
    self.process_points(points_to_process)
        

  def process_connections(self, connections: List[Tuple[Point, Tuple[int,int]]]):
    for point, v in connections:
      for adj in Solution.adjacent_map[v]:
        location = tuple([a+b for a,b in zip(adj, point.location)])
        if location in Point.points:
          point.connect(Point.points[location])

  def process_points(self, points: List[Point]):
    points_to_check = deque(points)
    while points_to_check:
      point = points_to_check.popleft()
      # print(point.location, point.available_connections, point.connections)
      # print(self.get_grid_str())
      point.check_available()
      if len(point.connections) != 2:
        points_to_check.append(point)

  def calc_processing(self):
    total = 0
    for i in range(Point.m):
      for j in range(Point.n):
        v = str(Point.points[(i,j)])
        factor = (1 + i + 1000 * j)
        total += Solution.processing_times[v] * factor
    return total

  def get_grid_str(self):
    grid_str = ''
    for i in range(Point.m):
      line = ''
      for j in range(Point.n):
        line += str(Point.points[(i,j)])
      grid_str += line + '\n'
    return grid_str

  @timer
  def get_print_time(self):
    # print(self.get_grid_str())
    return self.calc_processing()
    # self.print_grid()
    # return self.calc_processing()

if __name__ == "__main__":
  Solution(sys.argv[1]).get_print_time()
