import sys

from common.decorator import timer

class Solution:
  def __init__(self, filename):
    self.parse_file(filename)

  def parse_file(self, filename):
    f = open(filename)
    self.tree_map = [[c == '#' for c in line] for line in f.readlines()]
    self.m = len(self.tree_map)
    self.n = len(self.tree_map[0])

  def is_square(self, row, idx, dist):
    if idx + dist >= self.n or row + dist >= self.m:
      return False

    return self.tree_map[row][idx] and self.tree_map[row][idx + dist] and self.tree_map[row + dist][idx] and self.tree_map[row + dist][idx + dist]

  @timer
  def get_squares(self):
    square_count = 0
    for r,row in enumerate(self.tree_map):
      indexes = [i for i,c in enumerate(row) if c]
      idx_len = len(indexes)
      for i in range(idx_len):
        for j in range(i+1,idx_len):
          dist = indexes[j] - indexes[i]
          if self.is_square(r,indexes[i],dist):
            square_count += 1
    return square_count

if __name__ == "__main__":
  Solution(sys.argv[1]).get_squares()