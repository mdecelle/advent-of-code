from collections import deque
import sys
from typing import Dict, List, Set, Tuple

from common.decorator import timer

class Grid:
  adjacent = [(-1,0), (1,0), (0,-1), (0,1)]

  def __init__(self):
    self.available = set()
    self.robots = set()
    self.shelters = set()

  def get_robot_distance(self, robot_location):
    instruction_count = 0
    possible_locations = [robot_location]
    visited = set()
    while True:
      new_locations = []
      for location in possible_locations:
        if location in visited:
          continue
        visited.add(location)
        if location in self.shelters:
          return instruction_count
        new_locations += self.get_available_steps(location)
      possible_locations = new_locations
      instruction_count += 1

      
    
  def get_available_steps(self, location):
    points = []
    for adj in self.adjacent:
      point = tuple([a+b for a,b in zip(adj, location)])
      if point in self.available:
        points.append(point)
    return points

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
            grid.robots.add(point)
          elif c == 'S':
            grid.available.add(point)
            grid.shelters.add(point)
          elif c == '.':
            grid.available.add(point)
        
  @timer
  def get_instruction_product(self):
    total_product = 1
    for grid in self.grids:
      steps = 0
      for robot in grid.robots:
        steps += grid.get_robot_distance(robot)
      total_product *= steps
    return total_product

if __name__ == "__main__":
  Solution(sys.argv[1]).get_instruction_product()
