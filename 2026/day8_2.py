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
    self.start += 100000000000000
    self.end = self.start + length
    self.seed_len = len(self.seed)

  def get_char_at_idx(self, idx):
    if idx < self.seed_len:
      return self.seed[idx]

    return self.get_char_at_idx(self.get_prior_idx(idx))

  def get_prior_idx(self, idx):
    n = idx - self.seed_len + 1
    d = int((1 + (n-1)*8) ** (1/2))
    t = (d-1) // 2 + 1
    offset = (t * (t-1)) // 2
    n -= offset
    return t + t - n - 1
    
  @timer
  def get_password(self):
    password = ''.join([self.get_char_at_idx(i) for i in range(self.start, self.end)])
    return password

if __name__ == "__main__":
  Solution(sys.argv[1]).get_password()
