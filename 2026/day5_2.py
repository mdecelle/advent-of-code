from collections import defaultdict
import sys

from common.decorator import timer

class Button:
  def __init__(self, push_function):
    self.button = push_function

  def apply(self, val):
    return self.button(val)

class Solution:
  def __init__(self, filename):
    self.filename = filename
    self.get_buttons()

  def get_buttons(self):
    f = open(self.filename)
    self.buttons = []
    for button_str in f.readline().strip().split(' '):
      button_str = button_str[1:-1]
      if button_str == 'oct':
        self.buttons.append(self.get_octal_button())
      elif button_str == 'bksp':
        self.buttons.append(self.get_backspace_button())
      elif button_str.startswith('*'):
        self.buttons.append(self.get_multiply_button(int(button_str[1:])))
      elif button_str.startswith('/'):
        self.buttons.append(self.get_divide_button(int(button_str[1:])))
      elif '->' in button_str:
        v1, v2 = button_str.split('->')
        self.buttons.append(self.get_convert_button(int(v1), int(v2)))
      else:
        self.buttons.append(self.get_append_button(int(button_str)))
    
  def get_append_button(self, val):
    s_val = str(val)
    return Button(lambda v: int(str(v) + s_val) if v != 0 else val)

  def get_multiply_button(self, val):
    return Button(lambda v: v * val)

  def get_divide_button(self, val):
    return Button(lambda v: v // val)

  def get_convert_button(self, v1, v2):
    s_v1 = str(v1)
    s_v2 = str(v2)
    return Button(lambda v: int(str(v).replace(s_v1, s_v2)))

  def get_octal_button(self):
    return Button(lambda v: int(oct(v)[2:]))

  def get_backspace_button(self):
    return Button(lambda v: int(str(v)[:-1]) if len(str(v)) > 1 else 0)
  
  @timer
  def get_possible_values(self):
    button_vals = set()
    new_vals = set([0])
    while len(new_vals) > 0:
      test_vals = list(new_vals)
      button_vals |= new_vals
      new_vals = set()
      for val in test_vals:
        for button in self.buttons:
          new_val = button.apply(val)
          if len(str(new_val)) <= 4 and new_val not in button_vals:
            new_vals.add(new_val)
    return sum(button_vals)

if __name__ == "__main__":
  Solution(sys.argv[1]).get_possible_values()