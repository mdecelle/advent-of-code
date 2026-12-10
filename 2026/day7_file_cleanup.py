position = set()
relative = set()
between = set()
for line in open('files/input_7.txt').readlines():
  if 'is at' in line:
    position.add(line)
  elif 'between' in line:
    between.add(line)
  else:
    relative.add(line)

open('files/input_7_position.txt', '+w').writelines(position)
open('files/input_7_relative.txt', '+w').writelines(relative)
open('files/input_7_between.txt', '+w').writelines(between)