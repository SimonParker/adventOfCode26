import sys

if len(sys.argv) != 2:
  print("ERROR: bad args")
  exit()
file = sys.argv[1]
code = ""
with open(file, "r") as f:
  for line in f:
    code = line.strip()

steps = 0

order = "rvbgyo"

counts = [code.count(x) for x in order]

print(counts)
cp = counts.copy()
while cp[-1] == 0:
  cp = cp[0:-1]

for i in range(len(counts)):
  steps += 6 * counts[i] 
steps -= len(cp) - 1

print(steps)
