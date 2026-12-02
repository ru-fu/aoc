import sys

inputfile = ""

if len(sys.argv) == 2:
  inputfile = sys.argv[1] + ".txt"
else:
  inputfile = "input" + sys.argv[0][3:5] + ".txt"

positions = {"r": 0,
             "o": 1,
             "y": 2,
             "g": 3,
             "b": 4,
             "v": 5}

length = len(positions)

def get_distance(pos,goto):
  new_pos = positions[goto]
#  print("new_pos: " + str(new_pos) + " pos: " + str(pos))
  if new_pos == pos:
    return (length, new_pos)
  if new_pos > pos:
      return (new_pos - pos, new_pos)
  if new_pos < pos:
      return (length - pos + new_pos, new_pos)

def find_best(pos,where):
  max = 0
  new_pos = 0
  which = ""
  for x in "".join(set(where)):
    (maxi,posi) = get_distance(pos,x)
    if maxi > max:
      max = maxi
      new_pos = posi
      which = x
  return (new_pos, which)
    
def rearrange(which):

  pos = 0
  new_program = ""
  left = which

  while not left == "":
    (new_pos, best) = find_best(pos,left)
#    print(new_pos)
#    print(best)
    no = left.count(best)
    for i in range(no):
      new_program += best
#    print(new_program)
    left = "".join([x for x in left if not x == best])
#    print(left)
    pos = new_pos

  return new_program
  
with open(inputfile,"r") as input:

  for line in input:
    program = line.rstrip()

def run_part1():

  pos = 0
  dist = 0

  for ins in program:
    (move, pos) = get_distance(pos,ins)
    print("Move: " + str(move))
    print("To position: " + str(pos) + " ("+ins+")")
    dist += move

  print(dist)

def run_part2():

  global program

  new_program = rearrange(program)

  print("New program: " + new_program)

  program = new_program

run_part1()
run_part2()
run_part1()
