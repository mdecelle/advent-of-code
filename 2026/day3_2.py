import bisect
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
    self.tree_idxes = [[i for i,c in enumerate(row) if c] for row in self.tree_map]

  def is_square(self, row, col, row_dist, col_dist):
    for _ in range(4):
      if 0 <= row < self.m and 0 <= col < self.n and self.tree_map[row][col]:
        row += row_dist
        col += col_dist
        row_dist,col_dist = -col_dist,row_dist
      else:
        return False
    return True

  def get_right_side_distances(self, row, col):
    distances = []
    for i in range(row, self.m):
      start = bisect.bisect(self.tree_idxes[i],col)
      end = len(self.tree_idxes[i])
      for j in range(start, end):
        distances.append((i - row, self.tree_idxes[i][j] - col))
    return distances

  @timer
  def get_squares(self):
    square_count = 0
    for row in range(self.m):
      for col in self.tree_idxes[row]:
        for row_dist,col_dist in self.get_right_side_distances(row,col):
          if self.is_square(row, col, row_dist,col_dist):
            square_count += 1
    return square_count

if __name__ == "__main__":
  Solution(sys.argv[1]).get_squares()