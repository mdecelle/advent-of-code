import sys

from common.decorator import timer

indexes = {v:i for i,v in enumerate('roygbv')}

def parse_file(filename):
  f = open(filename)
  return f.readline().strip()

@timer
def solution(filename):
  sequence = parse_file(filename)
  distance = 0
  idx = 0
  for s in sequence:
    new_idx = indexes[s]
    traveled = (new_idx - idx) % 6
    idx = new_idx
    if traveled == 0:
      distance += 6
    else:
      distance += traveled
  return distance


if __name__ == "__main__":
  solution(sys.argv[1])