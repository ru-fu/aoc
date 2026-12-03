import sys

inputfile = ""

if len(sys.argv) == 2:
  inputfile = sys.argv[1] + ".txt"
else:
  inputfile = "input" + sys.argv[0][3:5] + ".txt"

with open(inputfile,"r") as input:

  grid = []
  
  for i,line in enumerate(input):
    for j, char in enumerate(line.strip()):
      if char == "#":
        grid.append((i,j))

  max_rows = i
  max_cols = j

  

def check_pair(t1,t2):

  global grid
  
  dist = t2[1] - t1[1]
#  print(dist)

  if not (t1[0] + dist, t1[1]) in grid:
    return False
  elif (t1[0] + dist, t2[1]) in grid:
    print("Square: " + str(t1) + " " + str(t2))
    return True
  else:
    return False

def check_pair2(t1,t2):

  global grid
  
  dist_cols = t2[1] - t1[1]
  dist_rows = t2[0] - t1[0]
  #print(dist_cols) 
  #print(dist_rows) 

  # We never want to check backwards
  if dist_cols < 0 or dist_rows < 0:
    #print("Invalid check:"  + str(t1) + " " + str(t2))
    return False
  
  if not (t1[0] + dist_cols, t1[1] - dist_rows) in grid:
    #print("Nope: " + str(t1) + " " + str(t2))
    return False
  elif (t2[0] + dist_cols, t2[1] - dist_rows) in grid:
    print("Square: " + str(t1) + " " + str(t2))
    return True
  else:
    #print("Almost: " + str(t1) + " " + str(t2))
    return False
        
def run_part1():

  result = 0

  for tree in grid:
    col = tree[1] + 1
    while col <= max_cols:
      if (tree[0],col) in grid:
        if check_pair(tree,(tree[0],col)):
          result += 1
      col += 1

  print(result)

def run_part2():

  print(grid)

  # check each point that is to the right (no matter which row)

  result = 0

  for tree in grid:
    col = tree[1] + 1
    while col <= max_cols:
      for row in range(max_rows + 1):
        if (row,col) in grid:
          if check_pair2(tree,(row,col)):
            result += 1
      col += 1

  print(result)

run_part1()
run_part2()
