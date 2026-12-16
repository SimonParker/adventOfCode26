import sys

if len(sys.argv) != 2:
  print("ERROR: bad args")
  exit()
file = sys.argv[1]

grid = []

with open(file, "r") as f:
  for line in f:
    grid.append(line.strip())

count = 0
for i in range(len(grid)): #row
  for j in range(len(grid)): #col
    if grid[i][j] == '#':
      for k in range(1, min(len(grid) - j, len(grid) - i)):
        if grid[i+k][j] == '#' and grid[i][j+k] == '#' and grid[i+k][j+k] == '#':
          count += 1
print(count)
          
          
