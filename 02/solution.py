import os
from collections import Counter

def loaddata(filename = "input.txt"):
    # Get the directory of the current script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_file_path = os.path.join(script_dir, filename)
    with open(data_file_path) as f:
        lines = f.readlines()
    return lines

def day2Part1(filename = "input.txt"):
    steps = loaddata(filename)[0].strip()
    path = {"r":0,
            "o":1,
            "y":2,
            "g":3,
            "b":4,
            "v":5}
    start=0
    distance = 0
    for s in steps[:]:
        index = path[s]
        if index > start:
            distance += index-start
        elif index == start:
            distance += len(path)
        else:
            distance += len(path) - start + index
        start = index
    return distance

def day2Part2(filename = "input.txt"):
    steps = loaddata(filename)[0].strip()
    counts = Counter(steps)
    path = {"r":0,
            "o":1,
            "y":2,
            "g":3,
            "b":4,
            "v":5}
    order = "rvbgyo"
    start=0
    distance = 0
    for o in order[:]:
        index = "roygbv".find(o)
        if counts[o] == 0:
            continue
        distance += (counts[o]-1)*len(path)
        if index > start:
            distance += index-start
        else:
            distance += len(path) - start + index
        start = index
        #print(f"start {o},  {counts[o]},  {counts[o]*len(path)}, {distance}")
    return distance


if __name__ == '__main__':

    distance = day2Part1()
    print(f"Part 1:  {distance} steps")

    distance = day2Part2()
    print(f"Part 2:  {distance} steps")
