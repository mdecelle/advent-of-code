import bisect
import sys

from common.decorator import timer

class Solution:
  def __init__(self, filename):
    self.filename = filename
    self.parse_file()

  def parse_file(self):
    with open(self.filename) as f:
      self.instructions = [self.parse_line(line.strip()) for line in f.readlines()]

  def parse_line(self, line: str):
    line = line[6:]
    if 'if' in line:
      f, c  = line.split(' if ')
    else:
      f, c = line, None

    if '+' in f:
      _, val = f.split(' + ')
      operation = self.addition(int(val))
    else:
      val, _ = f.split(' - ')
      operation = self.subtraction(int(val))
    return self.parse_condition(operation, c)


  def parse_condition(self, operation, condition_str):
    if condition_str is None:
      return operation
    
    if '<' in condition_str:
      _, val = condition_str.split(' < ')
      return self.lesser(operation, int(val))
    else:
      _, val = condition_str.split(' > ')
      return self.greater(operation, int(val))

  def addition(self, val):
    def func(intervals):
      return self.scale_intervals(intervals, val)
    return func

  def subtraction(self, val):
    def func(intervals):
      intervals = self.negate_intervals(intervals)
      intervals = self.scale_intervals(intervals, val)
      return intervals
    return func

  def greater(self, operation, val):
    def func(intervals):
      below, above = self.split_intervals(intervals, val+1)
      above = operation(above)
      return self.merge_intervals(below, above)
    return func

  def lesser(self, operation, val):
    def func(intervals):
      below, above = self.split_intervals(intervals, val)
      below = operation(below)
      return self.merge_intervals(below, above)
    return func

  def merge_intervals(self, intervals_1, intervals_2):
    l1, l2 = len(intervals_1), len(intervals_2)
    i1, i2 = 0, 0
    v1, c1 = intervals_1[i1]
    v2, c2 = intervals_2[i2]
    new_intervals = []
    while i1 < l1 or i2 < l2:
      v1, c1 = intervals_1[i1] if i1 < l1 else (float('inf'), 0)
      v2, c2 = intervals_2[i2] if i2 < l2 else (float('inf'), 0)
      if v1 == v2:
        new_intervals.append((v1, c1 + c2))
        i1 += 1
        i2 += 1
      elif v1 < v2:
        new_intervals.append((v1, c1 + intervals_2[i2-1][1]))
        i1 += 1
      else:
        new_intervals.append((v2, c2 + intervals_1[i1-1][1]))
        i2 += 1
    return new_intervals

  def negate_intervals(self, intervals):
    r_intervals = [(-val+1,count) for val, count in intervals[::-1]]
    new_intervals = [(float('-inf'), r_intervals[0][1])]
    for i in range(len(r_intervals)-1):
      val = r_intervals[i][0]
      count = r_intervals[i+1][1]
      new_intervals.append((val, count))
    return new_intervals

  def scale_intervals(self, intervals, scale):
    return [(val+scale, count) for val, count in intervals]

  def split_intervals(self, intervals, val):
    idx = bisect.bisect_left(intervals,(val,-1))
    above_prefix = [(float('-inf'),0)]
    if idx == len(intervals) or intervals[idx][0] != val:
      above_prefix.append((val,intervals[idx-1][1]))
    above = above_prefix + intervals[idx:]
    below = intervals[:idx] + [(val,0)]
    return [below, above]
        
  @timer
  def accumulate(self):
    intervals = [(float('-inf'),1)]
    for instruction in self.instructions:
      intervals = instruction(intervals)
    idx = bisect.bisect_right(intervals, (2026,float('inf')))
    return intervals[idx-1][1]
      

if __name__ == "__main__":
  Solution(sys.argv[1]).accumulate()
