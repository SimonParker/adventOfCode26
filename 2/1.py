import sys

if len(sys.argv) != 2:
  print("ERROR: bad args")
  exit()
file = sys.argv[1]
code = ""
with open(file, "r") as f:
  for line in f:
    code = line.strip()

path = "roygbv"
pos = 0
steps = 0

for letter in code:
  done = False
  while not done:
    pos = (pos + 1) % len(path)
    steps += 1
    if path[pos] == letter:
      done = True

print(steps)
