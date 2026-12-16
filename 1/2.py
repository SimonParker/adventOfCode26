import sys

if len(sys.argv) != 2:
  print("ERROR: bad args")
  exit()
file = sys.argv[1]
input_list = []
with open(file, "r") as f:
  input_list = [int(x.strip()) for x in list(f)]

d = {}
for item in input_list:
  if item in d:
    d[item] += 1
  else:
    d[item] = 1

mins = []
for i in range(3):
  mode_key = min(d, key = d.get)
  mins.append(mode_key)
  del d[mode_key]

print(mins)
print(f"{mins[0] * mins[1] * mins[2]}")
