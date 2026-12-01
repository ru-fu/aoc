import sys

inputfile = ""

if len(sys.argv) == 2:
  inputfile = sys.argv[1] + ".txt"
else:
  inputfile = "input" + sys.argv[0][3:5] + ".txt"

index = {}
  
with open(inputfile,"r") as input:

  for line in input:
    i_d = int(line.rstrip())
    if i_d in index:
      index[i_d] = index[i_d] + 1
    else:
      index[i_d] = 1
  

def my_sort(n):
  return n[1]

index_list = []

def run_part1():

  for i_d in index:
    index_list.append((i_d,index[i_d]))

  index_list.sort(key = my_sort, reverse = True)

  mult = 1
  for i in range(3):
    mult = mult * index_list[i][0]

  print(mult)

def run_part2():

  index_list.sort(key = my_sort, reverse = False)

  mult = 1
  for i in range(3):
    mult = mult * index_list[i][0]

  print(mult)

run_part1()
run_part2()
