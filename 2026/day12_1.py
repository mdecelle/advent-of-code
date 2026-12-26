from collections import defaultdict
import heapq
import sys

from common.decorator import timer

class Room:
  all_rooms = {}
  directions = ['T', 'B', 'L', 'R']
  reverse_direction = {'T':'B', 'B':'T', 'L':'R', 'R':'L'}
  adjacent_map = {'T': (-1,0), 'B': (1,0), 'L': (0,-1), 'R': (0,1)}

  def __init__(self, id, base, expand):
    self.n = len(base)
    self.mid_point = self.n // 2
    self.doors = {'T':(0,self.mid_point), 'B':(self.n-1, self.mid_point), 'L':(self.mid_point,0), 'R':(self.mid_point,self.n-1)}
    self.id = id
    self.expand = expand
    self.all_rooms[id] = self
    self.path_costs = []
    self.path_costs.append(self.parse_base(base))

  def parse_base(self, grid):
    m, n = len(grid), len(grid[0])

    adjacencies = {}
    for i in range(m):
      for j in range(n):
        if grid[i][j] == '.':
          adjacent = []
          for a,b in [(-1,0), (1,0), (0,-1), (0,1)]:
            a += i
            b += j
            if 0 <= a < m and 0 <= b < n and grid[a][b] == '.':
              adjacent.append((1, (a,b)))
          adjacencies[(i,j)] = adjacent
    
    path_costs = defaultdict(dict)
    for i, start in enumerate(Room.directions):
      for end in Room.directions[i+1:]:
        dist = self.find_base_distance(adjacencies, self.doors[start], self.doors[end])
        if dist:
          path_costs[start][end] = dist
          path_costs[end][start] = dist
    return path_costs
    
  def find_base_distance(self, adjacencies, start, end):
    visited = set()
    points = [(1,start)]
    while points:
      dist, point = heapq.heappop(points)
      if point == end:
        return dist
      if point in visited:
        continue
      visited.add(point)
      
      for cost, location in adjacencies[point]:
        heapq.heappush(points, (dist + cost, location))
        
  def build_map(self, depth):
    if (cost_len := len(self.path_costs)) < depth:
      self.build_map(depth - 1)
    elif cost_len > depth:
      return
    
    self.path_costs.append(defaultdict(dict))
    for door in self.doors:
      self.path_costs[depth][door] = self.find_distances(depth-1, door, self.doors[door])

  def find_distances(self, depth, start_direction, start_location):
    m,n = len(self.expand), len(self.expand[0])
    visited = set()
    points = [(1,start_direction,start_location)]
    exits = {}
    while points:
      dist, direction, point = heapq.heappop(points)
      if point in visited:
        continue
      visited.add(point)
      i,j = point
      if (not 0 <= i < m) or (not 0 <= j < n):
        exit_direction = Room.reverse_direction[direction]
        exit_distance = dist - 1
        exits[exit_direction] = exit_distance
        continue

      Room.all_rooms[self.expand[i][j]].build_map(depth)
      costs = Room.all_rooms[self.expand[i][j]].path_costs[depth][direction]
      for cost_direction in costs:
        a,b = Room.adjacent_map[cost_direction]
        a += i
        b += j
        heapq.heappush(points, (dist + costs[cost_direction], Room.reverse_direction[cost_direction], (a,b)))
    return exits

class Solution:
  def __init__(self, filename):
    self.filename = filename
    self.parse_file()

  def parse_file(self):
    id, base, expand = None, [], []
    with open(self.filename) as f:
      for line in f.readlines():
        line = line.strip()
        if line == '':
          continue          
        elif line.startswith('Room'):
          if id:
            Room(id, base, expand)
          base, expand = [], []
          id = line[6]
        elif line.startswith('.') or line.startswith('#'):
          base.append(line)
        else:
          expand.append(line)
      Room(id, base, expand)

  @timer
  def find_path(self):
    Room.all_rooms['T'].build_map(9)
    return Room.all_rooms['T'].path_costs[9]['L']['R'] - 1

if __name__ == "__main__":
  Solution(sys.argv[1]).find_path()