import sys

from common.decorator import timer

class Grid:
  directions = ['T', 'B', 'L', 'R']
  coordinate_map = {'T': (-1,0), 'B': (1,0), 'L': (0,-1), 'R': (0,1)}
  connected_map = {'T':{'|','F','7'}, 'B': {'|','J','L'}, 'L': {'-','F','L'}, 'R': {'-','7','J'}}
  opposite_direction = {'T':'B', 'B':'T', 'L':'R', 'R':'L'}
  connected_lookup = {}
  for d1 in directions:
    for d2 in directions:
      if d1 == d2:
        continue
      op1, op2 = opposite_direction[d1], opposite_direction[d2]
      connected_lookup[(d1,d2)] = (connected_map[op1] & connected_map[op2]).pop()


  def __init__(self, grid):
    self.grid = grid
    self.m = len(self.grid)
    self.n = len(self.grid[0])

  def is_connected(self, point, direction):
    connected_point = tuple(p+a for p,a in zip(point, Grid.coordinate_map[direction]))
    if not self.in_grid(connected_point):
      return False
    i,j = connected_point
    v = self.grid[i][j]
    if v == '.':
      return None
    return v in self.connected_map[direction]

  def get_adjacent_values(self, point):
    adj = {}
    for d in Grid.directions:
      i,j = [a+b for a,b in zip(point, Grid.coordinate_map[d])]
      adj_point = (i,j)
      if self.in_grid(adj_point):
        adj[adj_point] = self.grid[i][j]
    return adj

  def in_grid(self, point):
    i,j = point
    return 0 <= i < self.m and 0 <= j < self.n

  def update(self, point, value):
    i,j = point
    self.grid[i][j] = value

  def connect(self, point, d1, d2):
    i,j = point
    self.grid[i][j] = self.connected_lookup[(d1,d2)]

  def __repr__(self):
    table = ''
    for row in self.grid:
      table += ''.join(row) + '\n'
    return table

class Solution:
  processing_times = {'.':0, '#':0, '|':2, '-':3, 'F':5, '7':7, 'L':11, 'J':13}

  def __init__(self, filename):
    self.filename = filename
    self.parse_file()

  def parse_file(self):
    with open(self.filename) as f:
      grid = [[c for c in line.strip()] for line in f.readlines()]
      self.grid = Grid(grid)


  def find_trace(self, point):
    connected = None
    un_connected = None
    for dir in Grid.directions:
      v = self.grid.is_connected(point, dir)
      if v is None:
        continue
      elif v:
        if connected is not None:
          self.grid.connect(point, connected, dir)
          return True
        else:
          connected = dir
      else:
        if un_connected is not None:
          d1, d2 = [d for d in Grid.directions if d != un_connected and d != dir]
          self.grid.connect(point, d1, d2)
          return True
        else:
          un_connected = dir
    return False

  def fill_traces(self):
    to_process = []
    for i, row in enumerate(self.grid.grid):
      for j, c in enumerate(row):
        if c == '.':
          to_process.append((i,j))

    while to_process:
      point = to_process.pop()
      if self.find_trace(point):
        for adj in (adjacent := self.grid.get_adjacent_values(point)):
          if adjacent[adj] == '.':
            to_process.append(adj)

  def calc_processing(self):
    total = 0
    for i, row in enumerate(self.grid.grid):
      for j, v in enumerate(row):
        factor = (1 + i + 1000 * j)
        total += Solution.processing_times[v] * factor
    return total


  @timer
  def get_print_time(self):
    self.fill_traces()
    return self.calc_processing()

if __name__ == "__main__":
  Solution(sys.argv[1]).get_print_time()
