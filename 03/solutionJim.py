import os

def loaddata(filename = "input.txt"):
    # Get the directory of the current script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_file_path = os.path.join(script_dir, filename)
    with open(data_file_path) as f:
        lines = f.readlines()
    return lines

def parse_grids(lines):
    grids = []
    current = []

    for raw in lines:
        line = raw.rstrip("\n")
        if line == "":
            if current:
                grids.append(current)
                current = []
            continue
        current.append(line)

    if current:
        grids.append(current)

    return grids

def load_grids(filename = "testdata.txt"):
    return parse_grids(loaddata(filename))

def square(grid, x, y, s):
    return grid[y][x+s] == "#" and grid[y+s][x+s] == "#" and grid[y+s][x] == "#"

def rotate_square(grid, x, y, s, lx, ly):
    t=0
    rots = 0
    while y+s+t < ly and x-t>=0:
        rots+= grid[y+t][x+s] == "#" and grid[y+s+t][x+s-t] == "#" and grid[y+s][x-t] == "#"
        t+=1
    return rots

def count_squares(grid):
    lx = len(grid[0])
    ly = len(grid)
    squares = 0
    for iy, row in enumerate(grid):
        for ix, ch in enumerate(row):
            for s in range(1, min(lx - ix, ly - iy)):
                if ch == '#':
                    squares += square(grid, ix, iy, s)
    return squares

def rotated_squares(grid):
    lx = len(grid[0])
    ly = len(grid)
    squares = 0
    for iy, row in enumerate(grid):
        for ix, ch in enumerate(row):
            for s in range(1, min(lx - ix, ly - iy)):
                if ch == '#':
                    squares += rotate_square(grid, ix, iy, s, lx, ly)
    return squares


def day3Part1(filename = "input.txt"):
    grids = load_grids(filename)
    for i, grid in enumerate(grids, start=1):
        squares = count_squares(grid)
        print(f"Part 1 {filename} {i}: {squares} squares")

def day3Part2(filename = "input.txt"):
    grids = load_grids(filename)
    for i, grid in enumerate(grids, start=1):
        squares = rotated_squares(grid)
        print(f"Part 2 {filename} {i}: {squares} squares")

if __name__ == '__main__':

    squares = day3Part1("input.txt")
    squares = day3Part1("testdata.txt")

    squares = day3Part2("input.txt")
    squares = day3Part2("testdata2.txt")

