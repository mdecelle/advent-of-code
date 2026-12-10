filenames = ['files/input_7_position.txt', 'files/input_7_relative.txt', 'files/input_7_between.txt']
for filename in filenames:
  lines = set()
  for line in open(filename).readlines():
      lines.add(line)
  open(filename, '+w').writelines(sorted(lines))