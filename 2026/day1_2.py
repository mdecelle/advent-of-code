import sys
from typing import Counter
from common.decorator import timer

def convert_line(line):
  return int(line)
  
@timer
def solution(filename):
  f = open(filename)
  c = Counter(convert_line(line) for line in f.readlines())
  counts = sorted([(c[key],key) for key in c], reverse=False)
  product = 1
  for _,k in counts[:3]:
    product *= k
  return product

if __name__ == "__main__":
  solution(sys.argv[1])