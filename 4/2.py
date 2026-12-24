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
      for k in range(i + 1, len(grid)):
        for l in range(j, len(grid)):
          if grid[k][l] == '#':
            offset = [k-i, l-j]
            if (l + offset[0] < len(grid)) and (k - offset[1] > -1) and (grid[k - offset[1]][l + offset[0]] == '#'):
              if (j + offset[0] < len(grid)) and (i - offset[1] > -1) and (grid[i - offset[1]][j + offset[0]] == '#'):
                count += 1
              
print(count)
          
          
