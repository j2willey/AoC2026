import os
import sys
sys.setrecursionlimit(10000)  # Default is 1000

def load_data(filename = "input.txt"):
    # Get the directory of the current script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_file_path = os.path.join(script_dir, filename)
    with open(data_file_path) as f:
        line = f.readlines()[0]
    buttons = [ b[1:-1]  for b in line.split()]
    return buttons

def button_press(button, val):
    if button == "oct":
        val = int(format(val, 'o'))
    elif button == "bksp":
        val //= 10
    elif "*" in button  :
        val *= int(button[1:])
    elif "/" in button  :
        val //= int(button[1:])
    elif "->" in button  :
        (fr, to) = button.split("->")
        val = int(str(val).replace(fr, to))
    else:
        val = int(str(val)+button)
    return val

def process(buttons, val, depth, numbers):
    if depth == 0:
        return
    depth -= 1
    for b in buttons:
        newval = button_press(b, val)
        numbers.add(newval)
        process(buttons, newval, depth, numbers)

def day5Part1(filename):
    buttons = load_data(filename)
    numbers = set()
    value = 0
    depth = 3
    process(buttons, value, depth, numbers)
    return sum(numbers)

def process2(buttons, start):
    visited = {start}
    stack = [start]
    while stack:
        val = stack.pop()
        for b in buttons:
            newval = button_press(b, val)
            if newval < 10000 and newval not in visited:
                visited.add(newval)
                stack.append(newval)
    return visited

def day5Part2(filename):
    buttons = load_data(filename)
    value = 0
    return sum(process2(buttons, value))

if __name__ == '__main__':

    filename = "input.txt"

    sumof = day5Part1(filename)
    print(f"Part 1:  {sumof} sum")

    sumof = day5Part2(filename)
    print(f"Part 2:  {sumof} sum")
