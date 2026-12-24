import sys

if len(sys.argv) != 2:
  print("ERROR: bad args")
  exit()
file = sys.argv[1]

codes = []

with open(file, "r") as f:
  for line in f:
    constraints = {}
    for i in range(len(line.strip())):
      if line[i] != '?':
        constraints[i] = line[i]
    codes.append((len(line.strip()),constraints))

#use these constraints to find a suitable barcode?
#brute force heheh


def it_fits(cons_t, string): #checks if a test string fits a given set of constraints
  true_string = ""
  while len(true_string) < cons_t[0]:
    true_string += string
  true_string = true_string[0:cons_t[0] + 1]
  for i in range(len(true_string)):
    if i in cons_t[1] and true_string[i] != cons_t[1][i]:
      return False
  return True

#generate r, o, y, g, b, v, rr, ro, ry, rg... etc until you are longer than the true_string

word = "roygbv"
def add_suffix(l): #adds the suffixes above to each element in a list
  new_l = []
  if len(l) == 0:
    for letter in word:
      new_l.append(letter)
  else:
    for item in l:
      for letter in word:
        new_l.append(item + letter)
  return new_l

all_codes = []
l = []
for i in range(max([x[0] for x in codes])):
  l = add_suffix(l)
  all_codes += l

total = 0
for item in codes:
  for code in all_codes: #bad names haha
    if it_fits(item, code):
      total += len(code)
      break

print(total)
