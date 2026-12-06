import sys
import networkx as nx
import matplotlib.pyplot as plt

inputfile = ""

if len(sys.argv) == 2:
  inputfile = sys.argv[1] + ".txt"
else:
  inputfile = "input" + sys.argv[0][3:5] + ".txt"

strings = {}

with open(inputfile,"r") as input:

  for line in input:
    connection = line.rstrip().split("-")
    for to in connection[1].split(","):
      if connection[0] in strings:
        strings[connection[0]].add(to)
      else:
        strings[connection[0]] = set()
        strings[connection[0]].add(to)
      if to in strings:
        strings[to].add(connection[0])
      else:
        strings[to] = set()
        strings[to].add(connection[0])

def find_max(strings):

  edges = {}
  for x,y in strings.items():
    edges[x] = len(y)

  print(edges)
  print("Maximum value: " + str(max(edges.values())))

  return [x for x in edges if edges[x] == max(edges.values())]

def find_min(strings):

  edges = {}
  for x,y in strings.items():
    edges[x] = len(y)

  print(edges)
  print("Minimum value: " + str(min(edges.values())))

  return [x for x in edges if edges[x] == min(edges.values())]

def reduce(strings):

  print(strings)

  minimum = find_min(strings)

  for m in minimum:
    if m in strings:
      remove = strings.pop(m)
    delete = []
    for one in strings:
      edges = strings[one]
      if m in edges:
        edges.remove(m)
        if len(edges) == 0:
          delete.append(one)
        else:
          strings[one] = edges

    for one in delete:
      strings.pop(one)

    print("Remove " + str(m))

  print(strings)

  return strings


class GraphVisualization:

    def __init__(self):

        # visual is a list which stores all
        # the set of edges that constitutes a
        # graph
        self.visual = []

    # addEdge function inputs the vertices of an
    # edge and appends it to the visual list
    def addEdge(self, a, b):
        temp = [a, b]
        self.visual.append(temp)

    # In visualize function G is an object of
    # class Graph given by networkx G.add_edges_from(visual)
    # creates a graph with a given list
    # nx.draw_networkx(G) - plots the graph
    # plt.show() - displays the graph
    def visualize(self):
        G = nx.Graph()
        G.add_edges_from(self.visual)
        nx.draw_networkx(G)
        plt.show()



def run_part1():

  global strings
  strings1 = strings.copy()

  while len(find_max(strings1)) > 1:
    strings1 = reduce(strings1)

  print(strings1)
  print(find_max(strings1))

def run_part2():

  global strings

  corners = find_min(strings)

  grid = {}

  x = 0
  y = 0

  current = corners[3]

  while current:
    grid[current] = (x,y)
    check = strings[current]
    current = None
    for one in check:
      if len(strings[one]) == 3 and not one in grid:
        x +=1
        current = one
        break
    for one in check:
       if one in corners and not one in grid:
        grid[one] = (x+1,y)
        current = None
        break

  while 1:
    x = 0
    y += 1

    current = None
    for one in strings[[a for a in grid if grid[a] == (0,y-1)][0]]:
      if not one in grid and len(strings[one]) == 3:
        current = one
    if not current:
      break

    while current:
      print(current)
      grid[current] = (x,y)
      check = strings[current]
      current = None
      above = [a for a in grid if grid[a] == (x+1,y-1)][0]
      for one in check:
        print("Checking: "+str(one))
        print(above)
        if len(strings[one]) == 4 and (not one in grid) and one in strings[above]:
          x +=1
          current = one
          break
      for one in check:
        if len(strings[one]) == 3 and (not one in grid) and one in strings[above]:
          grid[one] = (x+1,y)
          current = None
          print("here")
          break

  x = 0

  for one in strings[[a for a in grid if grid[a] == (0,y-1)][0]]:
    if not one in grid and len(strings[one]) == 2:
      current = one

  while current:
    print(current)
    grid[current] = (x,y)
    check = strings[current]
    current = None
    above = [a for a in grid if grid[a] == (x+1,y-1)][0]
    for one in check:
      print("Checking: "+str(one))
      print(above)
      if len(strings[one]) == 3 and (not one in grid) and one in strings[above]:
        x +=1
        current = one
        break
    for one in check:
      if len(strings[one]) == 2 and (not one in grid) and one in strings[above]:
        grid[one] = (x+1,y)
        current = None
        break

  print(grid)

  print(grid['1'])
  print(grid['2'])
  print(grid['3'])
  #print(grid['7'])
  print(grid['2026'])

#  for one in grid:
#    plt.scatter(grid[one][0], grid[one][1], color='red')
#    plt.text(grid[one][0], grid[one][1], '{}'.format(one))

#  plt.grid(True)
#  plt.show()

#run_part1()
run_part2()

"""
start with corner 0:
(36, 27) +11 +3
(7, 9) 18
(31, 36)
(12, 15)

(27, 36) +20 -6
(9, 7) 29 1
(36, 31)
(15, 12)

corner 1:
(13, 36) +34 -6
(31, 7)
(4, 31)
(25, 12)

(36, 13) +11 +17
(7, 31) 18
(31, 4)
(12, 25)

corner 2:
(13, 4) +34
(31, 33)
(4, 9)
(25, 28)

(4, 13) +43
(33, 31)
(9, 4)
(28, 25)

corner 3:
(27, 4) +20 +26
(9, 33) 29 59
(36, 9) 56 35
***(15, 28) 35 54***

(4, 27)
(33, 9)
(9, 36)
(28, 15)

"""
