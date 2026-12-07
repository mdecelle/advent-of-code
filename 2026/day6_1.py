from collections import defaultdict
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

  @timer
  def find_middle(self):
    node = self.find_corner()
    size = len(self.connections)
    in_connections = self.connections[node]
    for _ in range(int(size ** (1/2)) // 2):
      in_1, in_2 = list(in_connections)
      node = list((self.connections[in_1] & self.connections[in_2]) - set([node]))[0]
      in_connections = self.connections[node] - in_connections
    return node

if __name__ == "__main__":
  Solution(sys.argv[1]).find_middle()