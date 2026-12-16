file = "./in2.txt"
input_list = []
with open(file, "r") as f:
  input_list = [int(x.strip()) for x in list(f)]

d = {}
for item in input_list:
  if item in d:
    d[item] += 1
  else:
    d[item] = 1

maxs = []
for i in range(3):
  mode_key = max(d, key = d.get)
  maxs.append(mode_key)
  del d[mode_key]

print(maxs)
print(f"{maxs[0] * maxs[1] * maxs[2]}")
