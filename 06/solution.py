import os
from collections import defaultdict
import math

def load_lights(filename="input.txt"):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_file_path = os.path.join(script_dir, filename)
    with open(data_file_path) as f:
        return [line.strip() for line in f if line.strip()]

def parse_strings(strings):
    lights = defaultdict(set)
    for string in strings:
        (head, others) = string.split("-")
        for neighbor in others.split(","):
            lights[head].add(neighbor)
            lights[neighbor].add(head)
    corners = set()
    edges = set()
    core = set()
    for light, neighbors in lights.items():
        if len(neighbors) == 2:
            corners.add(light)
        elif len(neighbors) == 3:
            edges.add(light)
        elif len(neighbors) == 4:
            core.add(light)
        elif len(neighbors) < 2:
            print(f" ERROR: light {light} has too few neighbors {len(neighbors)}")
        else:
            print(f" ERROR: light {light} has too many neighbors {len(neighbors)}")
    return corners, edges, core, lights

def build_grid(corners, edges, lights):
    grid = []

    corner = next(iter(corners))
    right, down = lights[corner]
    row1 = [corner, right]
    row2 = [down]

    while row1[-1] in edges:
        nb1, nb2 = lights[row1[-1]] - {row1[-2]}
        if nb1 in edges or nb1 in corners:
            row1.append(nb1)
            row2.append(nb2)
        else:
            row1.append(nb2)
            row2.append(nb1)

    # Last cell of row2 (under the top-right corner)
    row2.append((lights[row1[-1]] - {row1[-2]}).pop())
    grid.append(row1)

    row0, row1, row2 = row1, row2, []

    while row1[0] not in corners:
        grid.append(row1)
        for light in row1:
            for nb in lights[light]:
                if nb not in row0 and nb not in row1:
                    row2.append(nb)
                    break
        row0, row1, row2 = row1, row2, []

    grid.append(row1)  # Append the bottom row

    return grid

def rotate_grid(grid):
    # rotate grid 90 clockwise
    if not grid:
        return []
    width = len(grid[0])
    if any(len(row) != width for row in grid):
        raise ValueError("rotate_grid expects a rectangular grid")
    return [list(row) for row in zip(*grid[::-1])]

def flip_grid(grid):
    # flip grid on vertical axis
    if not grid:
        return []
    width = len(grid[0])
    if any(len(row) != width for row in grid):
        raise ValueError("flip_grid expects a rectangular grid")
    return [list(reversed(row)) for row in grid]


def day6_part1(filename):
    load_lights(filename)
    strings = load_lights(filename)
    (corners, edges, core, lights) = parse_strings(strings)
    n = math.isqrt(len(lights))
    mid = (n // 2)
    grid = build_grid(corners, edges, lights)
    return grid[mid][mid]

def find_light(grid, target):
    for r, row in enumerate(grid):
        for c, val in enumerate(row):
            if val == target:
                return (r, c)
    return None

def check_grid(grid):
    # Use "1", "2", "3", "2026" instead if your grid stores strings
    p1 = find_light(grid, "1")
    p2 = find_light(grid, "2")
    p3 = find_light(grid, "3")

    # Calculate the offset needed to shift light 1 to (47, 30)
    dr = 47 - p1[0]
    dc = 30 - p1[1]

    # Verify that the exact same offset lands lights 2 and 3 on their targets
    if (p2[0] + dr, p2[1] + dc) == (29, 59) and (p3[0] + dr, p3[1] + dc) == (56, 35):
        r2026, c2026 = find_light(grid, "2026")
        return (r2026 + dr, c2026 + dc)

    return None

def day6_part2(filename):
    strings = load_lights(filename)
    corners, edges, core, lights = parse_strings(strings)
    grid = build_grid(corners, edges, lights)

    # Try all 8 orientations (4 rotations x original/flipped)
    for _ in range(2):
        for _ in range(4):
            coords = check_grid(grid)
            if coords is not None:
                return f"{coords[0]},{coords[1]}"
            grid = rotate_grid(grid)
        grid = flip_grid(grid)

    return None

if __name__ == '__main__':

    filename = "input.txt"
    instructions = day6_part1(filename)
    print(f"Part 1:  {instructions} instructions")

    instructions = day6_part2(filename)
    print(f"Part 2:  {instructions} instructions")
