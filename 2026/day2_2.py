import sys
from typing import Counter

from common.decorator import timer

seq = 'vbgyo'

def parse_file(filename):
  f = open(filename)
  return f.readline().strip()

@timer
def solution(filename):
  sequence = parse_file(filename)
  counts = Counter(sequence)
  distance = 0
  distance += 6 * counts['r']
  next_dist = 5
  for c in seq:
    if c in counts:
      distance += next_dist
      distance += 6 * (counts[c] - 1)
      next_dist = 5
    else:
      next_dist -= 1
  return distance


if __name__ == "__main__":
  solution(sys.argv[1])