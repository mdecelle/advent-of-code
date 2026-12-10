import sys

from common.decorator import timer

class Solution:
  def __init__(self, filename):
    self.filename = filename
    self.parse_file()

  def parse_file(self):
    f = open(self.filename)
    lines = f.readlines()
    self.seed = lines[0].removeprefix('Seed:').strip()
    self.start = int(lines[1].removeprefix('Password start:').strip()) - 1
    length = int(lines[2].removeprefix('Password length:').strip())
    self.end = self.start + length

  def extend_seed_by(self, size):
    s = size - 2
    e = s + size
    if s < 0:
      s = None
    self.seed += self.seed[e:s:-1]

  def build_seed(self):
    size = 1
    while len(self.seed) < self.end:
      self.extend_seed_by(size)
      size += 1
    
  @timer
  def get_password(self):
    self.build_seed()
    return self.seed[self.start:self.end]

if __name__ == "__main__":
  Solution(sys.argv[1]).get_password()
