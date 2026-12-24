from collections import deque
import heapq
import sys
from typing import Dict, List, Set, Tuple

from common.decorator import timer
sys.setrecursionlimit(10000)


class Point:
  adjacent_map = {'D': (-1,0), 'U': (1,0), 'L': (0,-1), 'R': (0,1)}
  all_points = {}

  def __init__(self, location, distance, available_points):
    self.location = location
    self.distance = distance
    self.all_points[location] = self
    self.adjacent: dict[str, Point] = {}
    self.build_adjacent(available_points)

  def build_adjacent(self, available_points):
    for dir in Point.adjacent_map:
      adj = Point.adjacent_map[dir]
      new_location = tuple([a+b for a,b in zip(self.location, adj)])
      if new_location in available_points:
        if new_location not in Point.all_points:
          Point(new_location, self.distance + 1, available_points)
        new_point = Point.all_points.get(new_location)
        self.adjacent[dir] = new_point
      else:
        self.adjacent[dir] = self

  def move(self, direction):
    new_position = self.adjacent[direction]
    return new_position.distance, new_position

  def __eq__(self, value):
    return value == self.location

  def __hash__(self):
    return hash(self.location)

  def __lt__(self, other):
    return other.location < self.location

  def __repr__(self):
    return str(self.location)

class Grid:
  directions = ['U','D','L','R']

  def __init__(self):
    self.available = set()
    self.robots = list()
    self.shelters = list()

  def solve_grid(self):
    for shelter in self.shelters:
      Point(shelter, 0, self.available)
    current_positions = tuple([Point.all_points[robot] for robot in self.robots])
    current_distance = max(p.distance for p in current_positions)
    possible_positions = [(current_distance, 0, current_positions)]
    seen_positions = set()
    while possible_positions:
      dist, moves, positions = heapq.heappop(possible_positions)
      if positions not in seen_positions:
        seen_positions.add(positions)
        moves += 1
        for dir in Grid.directions:
          moved = [list(pos.move(dir)) for pos in positions]
          pos_moved = list(zip(*moved))
          new_dist, new_pos = max(pos_moved[0]), tuple(pos_moved[1]) 

          if new_dist == 0:
            return moves
          heapq.heappush(possible_positions,(new_dist + moves, moves, new_pos))
    return -1

class Solution:
  def __init__(self, filename):
    self.filename = filename
    self.parse_file()

  def parse_file(self):
    self.grids: List[Grid] = []
    with open(self.filename) as f:
      grid = Grid()
      self.grids.append(grid)
      for i,line in enumerate(f.readlines()):
        line = line.strip()
        if line == '':
          grid = Grid()
          self.grids.append(grid)
          continue
        for j,c in enumerate(line):
          point = (i,j)
          if c == '@':
            grid.available.add(point)
            grid.robots.append(point)
          elif c == 'S':
            grid.available.add(point)
            grid.shelters.append(point)
          elif c == '.':
            grid.available.add(point)
        
  @timer
  def get_instruction_product(self):
    # print(self.grids[0].solve_grid())
    total_product = 1
    for grid in self.grids:
      count = grid.solve_grid()
      total_product *= count
      # break
    return total_product

if __name__ == "__main__":
  Solution(sys.argv[1]).get_instruction_product()
