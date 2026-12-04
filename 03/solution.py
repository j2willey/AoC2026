import os

def loaddata(filename):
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

def load_grids(filename):
    return parse_grids(loaddata(filename))

def to_points(grid):
    # Set of (x, y) for every '#'. Off-grid coordinates just aren't in the set,
    # so lookups never need bounds checks and can't wrap around.
    return {(x, y) for y, row in enumerate(grid) for x, ch in enumerate(row) if ch == "#"}

def is_square(points, x, y, s, t):
    # Corner A = (x, y) is in points; first side is (s, t), next side is (-t, s).
    return (x+s, y+t) in points and (x+s-t, y+s+t) in points and (x-t, y+s) in points

def count_squares(grid, tilted=False):
    # tilted=False: only axis-aligned squares (t = 0), Part 1.
    # tilted=True: every tilt t >= 0, Part 2.
    points = to_points(grid)
    size = max(len(grid), len(grid[0]))
    tilts = range(size) if tilted else [0]
    squares = 0
    for x, y in points:
        for s in range(1, size):
            for t in tilts:
                squares += is_square(points, x, y, s, t)
    return squares


def part1(filename):
    return [count_squares(grid) for grid in load_grids(filename)]

def part2(filename):
    return [count_squares(grid, tilted=True) for grid in load_grids(filename)]

if __name__ == '__main__':

    assert part1("testdata.txt") == [1, 1, 1, 1, 2, 2, 2, 2, 5, 30]
    assert part2("testdata2.txt") == [1, 1, 1, 1, 6, 6, 5, 196]
    print("Tests pass")

    print("Part 1:", part1("input.txt"))
    print("Part 2:", part2("input.txt"))

