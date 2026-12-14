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

    conditional = self.parse_condition(c)
    if '+' in f:
      _, val = f.split(' + ')
      return self.addition(int(val), conditional)
    else:
      val, _ = f.split(' - ')
      return self.subtraction(int(val), conditional)


  def parse_condition(self, condition_str):
    if condition_str is None:
      return self.true_condition()
    
    if '<' in condition_str:
      _, val = condition_str.split(' < ')
      return self.lesser(int(val))
    else:
      _, val = condition_str.split(' > ')
      return self.greater(int(val))

  def addition(self, val, conditional):
    return lambda x: (x + val if conditional(x) else x)

  def subtraction(self, val, conditional):
    return lambda x: (val - x if conditional(x) else x)

  def greater(self, val):
    return lambda x: x > val

  def lesser(self, val):
    return lambda x: x < val

  def true_condition(self):
    return lambda x: True
        
  @timer
  def accumulate(self):
    acc = 2026
    for instruction in self.instructions:
      acc = instruction(acc)
    return acc

if __name__ == "__main__":
  Solution(sys.argv[1]).accumulate()

# acc = acc + 48 if acc < 460
# acc = 1538 - acc
# acc = 2109 - acc if acc > 1055
# acc = acc + 513
# acc = acc + -8 if acc > 1554
# acc = 3937 - acc
# acc = 4773 - acc if acc > 2385
# acc = acc + 1 if acc > 2380
# acc = 4765 - acc if acc < 2382
# acc = acc + -1 if acc < 2384
# acc = 4769 - acc if acc < 2385
# acc = acc + -359