import sys

inputfile = ""

if len(sys.argv) == 2:
  inputfile = sys.argv[1] + ".txt"
  test = True
else:
  inputfile = "input" + sys.argv[0][3:5] + ".txt"
  test = False

values = {}
offsets = {}
betweens = {}
follows = {}

def parse_rules(line):
  
  if line.find("is at") > 0:
      l = line.strip().split(" is at ")
      if l[0] in values:
        print("OOOOOPS 1")
      values[l[0]] = tuple([int(x) for x in l[1].split(",")])
  if line.find("is between") > 0:
      l = line.strip().split(" is between ")
      l1 = tuple(l[1].split(" and "))
      if l[0] in betweens:
        betweens[l[0]].append(l1)
      else:
        betweens[l[0]] = [l1]
      if not l1[1] in follows:
        follows[l1[1]] = []
      follows[l1[1]].append((l1[0],l[0]))
      if not l1[0] in follows:
        follows[l1[0]] = []
      follows[l1[0]].append((l1[1],l[0]))
  if line.find("from") > 0:
      l = line.strip().split(" is ")
      l1 = l[1].split(" from ")
      
      if not l[0] in offsets:
        offsets[l[0]] = {}
      offsets[l[0]][l1[1]] = tuple([int(x) for x in l1[0].split(",")])
      if not l1[1] in offsets:
        offsets[l1[1]] = {}
      offsets[l1[1]][l[0]] = tuple([-1 * int(x) for x in l1[0].split(",")])

with open(inputfile,"r") as input:

  for line in input:
    parse_rules(line)


def print_new_rules(mark = False):

  if mark:
    markup = "#"
  else:
    markup = ""

  out = ""
  for one in values:
    out += markup + one + markup +" is at " + str(values[one][0]) + "," + str(values[one][1]) + "\n"
  for one in betweens:
    if not one in values:
      for pair in betweens[one]:
        out += markup + one + markup + " is between " +  markup + pair[0] +  markup + " and " +  markup + pair[1] + markup + "\n"
  for one in offsets:
    if not one in values:
      for key in offsets[one]:
        out +=  markup + one +  markup + " is " + str(offsets[one][key][0]) + "," + str(offsets[one][key][1]) + " from " +  markup + key + markup + "\n"

  return out
      

      
# clean up points that are the same:

duplicates = []

while 1:

  for one in offsets:
    if not len(offsets[one].values()) == len(set(offsets[one].values())):
#      print(one)
      dups = {}
      for key,value in offsets[one].items():
        if value not in dups:
          dups[value] = [key]
        else:
          dups[value].append(key)
      for key,value in dups.items():
        if len(value) > 1:
          duplicates.append(tuple(value))

  
    dups = {}
    for key,value in betweens.items():
      for one in value:
        if one not in dups:
          dups[one] = [key]
        elif key in dups[one]:
          continue
        else:
          dups[one].append(key)
    for key,value in dups.items():
      if len(value) > 1:
        duplicates.append(tuple(value))        

  if len(duplicates) == 0:
    break

  new_rules = print_new_rules(mark = True)

 # print(duplicates)

  for (a,b) in duplicates:
    if b == "SHOVEL" or b == "X":
      print(b + " is now " + a)
    new_rules = new_rules.replace("#"+b+"#","#"+a+"#")
    
  values = {}
  offsets = {}
  betweens = {}
  follows = {}

  new_rules = new_rules.replace("#","")

  for line in new_rules.split("\n"):
    parse_rules(line)  

  duplicates = []

#print(new_rules)
  
        
        
def calculate_offset(values,offsets):

  return (values[0] + offsets[0], values[1] + offsets[1])

def calculate_between(values1,values2):

  off1 = (values1[0] - values2[0]) / 2
  off2 = (values1[1] - values2[1]) / 2
  
  val1 = values1[0] - off1
  val2 = values1[1] - off2
  
  return (val1,val2)

def calculate_follow(values1,values2):

  val1 = 2 * values2[0] + values1[0]
  val2 = 2 * values2[1] + values1[1]
  
  return (val1,val2)


def resolve(queue, part=1):

  oldqueue = None

  while len(queue) > 0:
    if part == 2 and "X" in values:
      return
    print(len(values))
    if part == 3:
      if len(values) == 261:
        all_vals = set(values.keys())
        all_keys = set(offsets.keys()).union(set(betweens.keys())).union(set(follows.keys()))
        missing = all_keys - all_vals
        print(missing)
        break
    check = queue[-1]

    if check in values:
      queue.pop()
    else:
      if check in offsets:
        for one in offsets[check]:
          if one in values:
            values[check] = calculate_offset(values[one],offsets[check][one])
            queue.pop()
            break
          else:
            if not one in queue:
              queue.append(one)
      if (not check in values) and check in betweens:
        for one in betweens[check]:
          if not one[0] in values and not one[0] in queue:
            queue.append(one[0])
          if not one[1] in values and not one[1] in queue:
            queue.append(one[1])
          if one[0] in values and one[1] in values:
            values[check] = calculate_between(values[one[0]], values[one[1]])
            queue.pop()
            break
      if (not check in values) and check in follows:
        for one in follows[check]:
          if not one[0] in values and not one[0] in queue:
            queue.append(one[0])
          if not one[1] in values and not one[1] in queue:
            queue.append(one[1])
          if one[0] in values and one[1] in values:
            values[check] = calculate_follow(values[one[0]], values[one[1]])
            queue.pop()
            break

      if len(queue) > 0 and check == queue[-1]: #nothing changed
        queue.pop()
        queue.insert(0,check)
      
      
def run_part1():

#  print(offsets)
#  print(values)
  queue = ["SHOVEL"]

  resolve(queue)
              
#  print(values)
#  print(follows)
  print(values["SHOVEL"])

def run_part2():

  global test
  
  queue = ["X"]

#  if not test:
  resolve(queue, part = 3)

  print(print_new_rules())
  
  print(values["X"])
  print(values)

run_part1()
#run_part2()
