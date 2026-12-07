from collections import defaultdict
from math import lcm
import sys

from common.decorator import timer

class Solution:
  def __init__(self, filename):
    self.filename = filename
    self.connections = defaultdict(set)
    self.parse_file()

  def parse_file(self):
    f = open(self.filename)
    for line in f.readlines():
      self.parse_line(line.strip())

  def parse_line(self, line):
    node_str, connections_str = line.split('-')
    node = int(node_str)
    connection_list = [int(c) for c in connections_str.split(',')]
    for c in connection_list:
      self.connections[node].add(c)
      self.connections[c].add(node)

  def find_corner(self):
    for c in self.connections:
      if len(self.connections[c]) == 2:
        return c

  def get_coordinates(self):
    node = self.find_corner()
    self.size = int(len(self.connections) ** (1/2))
    self.coordinates = [None] * 2027
    self.grid = [[None] * self.size for _ in range(self.size)]
    self.grid[0][0] = node
    self.coordinates[node] = (0,0)

    for i in range(self.size):
      for j in range(self.size):
        if i == 0 and j == 0:
          continue
        if i > 0:
          top = self.grid[i-1][j]
          node = list(self.connections[top])[0]
          self.connections[node].remove(top)
          self.connections[top].remove(node)
          if 0 < j:
            left = self.grid[i][j-1]
            self.connections[node].remove(left)
            self.connections[left].remove(node)
        else:
          target = 3 if j < self.size - 1 else 2
          for c in self.connections[node]:
            if len(self.connections[c]) == target:
              break
          self.connections[c].remove(node)
          self.connections[node].remove(c)
          node = c
        self.grid[i][j] = node
        self.coordinates[node] = (i,j)

  def reduce_matrix(self, matrix):
    def align_column(col):
      l = lcm(matrix[0][col], matrix[1][col])
      f0 = l // matrix[0][col]
      f1 = l // matrix[1][col]
      matrix[0] = [v * f0 for v in matrix[0]]
      matrix[1] = [v * f1 for v in matrix[1]]
    align_column(0)
    matrix[1] = [v1 - v0 for v0,v1 in zip(matrix[0], matrix[1])]
    align_column(1)
    matrix[0] = [v0 - v1 for v0,v1 in zip(matrix[0], matrix[1])]
    s0 = matrix[0][0]
    matrix[0] = [v / s0 for v in matrix[0]]
    s1 = matrix[1][1]
    matrix[1] = [v / s1 for v in matrix[1]]
    return matrix

  def get_inputs(self):
    if 'sample' in self.filename:
      return [(11,20),(10,22),(12,20),7]
    else:
      return [(47,30),(29,59),(56,35),2026]

  @timer
  def find_coordinate(self):
    self.get_coordinates()
    c1,c2,c3,c_target = self.get_inputs()
    co1, co2, co3 = self.coordinates[1], self.coordinates[2], self.coordinates[3]
    v1 = [co1[0] - co2[0], co1[1] - co2[1], c1[0] - c2[0], c1[1] - c2[1]]
    v2 = [co1[0] - co3[0], co1[1] - co3[1], c1[0] - c3[0], c1[1] - c3[1]]
    matrix = [v1,v2]
    self.reduce_matrix(matrix)
    s1 = [matrix[0][2], matrix[1][2]]
    s2 = [matrix[0][3], matrix[1][3]]

    target = self.coordinates[c_target]
    target = [t-c for t,c in zip(target, co1)]
    target = [sum(t*s for t,s in zip(target, s1)), sum(t*s for t,s in zip(target, s2))]
    target = [t + c for t,c in zip(target,c1)]
    return target

if __name__ == "__main__":
  Solution(sys.argv[1]).find_coordinate()