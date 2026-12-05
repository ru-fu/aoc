import sys

inputfile = ""

if len(sys.argv) == 2:
  inputfile = sys.argv[1] + ".txt"
else:
  inputfile = "input" + sys.argv[0][3:5] + ".txt"

buttons = []

class Button:

  def __init__(self, text):

    if text == "[bksp]":
      self.which = "bksp"
      self.value1 = None
      self.value2 = None
    elif text == "[oct]":
      self.which = "oct"
      self.value1 = None
      self.value2 = None
    elif ">" in text:
      vals = text[1:-1].split("->")
      self.which = "repl"
      self.value1 = int(vals[0])
      self.value2 = int(vals[1])
    elif "/" in text:
      val = text[2:-1]
      self.which = "div"
      self.value1 = int(val)
      self.value2 = None
    elif "*" in text:
      val = text[2:-1]
      self.which = "mul"
      self.value1 = int(val)
      self.value2 = None
    else:
      val = text[1:-1]
      self.which = "app"
      self.value1 = int(val)
      self.value2 = None

  def __str__(self):
    out = "Button "+ self.which
    if self.value1:
      out += " with " + str(self.value1)
    if self.value2:
      out += ", " + str(self.value2)
    return out

  def push(self,cur):
    if self.which == "app":
      if int(cur) == 0:
        res = str(self.value1)
      else:
        res = cur + str(self.value1)
    elif self.which == "mul":
      res = str(int(cur) * self.value1)
    elif self.which == "div":
      res =  str(int(cur) // self.value1)
    elif self.which == "repl":
      res =  cur.replace(str(self.value1),str(self.value2))
    elif self.which == "oct":
      res =  str(oct(int(cur)))[2:]
    elif self.which == "bksp":
      if len(cur) == 1:
        res = "0"
      else:
        res = cur[:-1]
    else:
      print("Button doesn't exist.")

    if len(res) > 4:
      return cur
    else:
      return res

button_descs = []

with open(inputfile,"r") as input:

  for line in input:
    button_descs += line.rstrip().split(" ")

for button in button_descs:
  buttons.append(Button(button))

def run_part1():

  for button in buttons:
    print(button)

  display = "0"

  #for button in buttons:
  #  print(button.push(display))

  outputs = set(display)

  for i in range(3):
    new_outputs = []
    for cur in outputs:
      for button in buttons:
        result = button.push(cur)
        if not result in outputs:
          new_outputs.append(result)
    outputs.update(new_outputs)

  print(outputs)
  print(sum([int(x) for x in outputs]))

def run_part2():

  display = "0"

  outputs = set(display)

  new_outputs = [display]

  while len(new_outputs) > 0:
    new_outputs = []
    for cur in outputs:
      for button in buttons:
        result = button.push(cur)
        if not result in outputs:
          new_outputs.append(result)
    outputs.update(new_outputs)

  print(outputs)
  print(sum([int(x) for x in outputs]))

run_part1()
run_part2()
