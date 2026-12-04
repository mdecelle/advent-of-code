from collections import defaultdict
import sys

from common.decorator import timer

class Solution:
  def __init__(self, filename):
    self.filename = filename

  def parse_file(self):
    f = open(self.filename)
    return [line.strip() for line in f.readlines()]
   
  def test_instruction_size(self, size, color_indexes):
    used_indexes = set()
    for c in color_indexes:
      indexes = set(idx % size for idx in color_indexes[c])
      if len(indexes & used_indexes) > 0:
        return False
      used_indexes |= indexes
    return True
  
  def get_instruction_size(self, barcode):
    color_indexes = defaultdict(list)
    for i,c in enumerate(barcode):
      if c != '?':
        color_indexes[c].append(i)
    
    min_size = max(len(c),1)
    max_size = len(barcode) + 1
    for size in range(min_size, max_size):
      if self.test_instruction_size(size, color_indexes):
        return size
    
  @timer
  def count_instructions(self):
    instruction_count = 0
    for barcode in self.parse_file():
      instruction_count += self.get_instruction_size(barcode)
    return instruction_count

if __name__ == "__main__":
  Solution(sys.argv[1]).count_instructions()