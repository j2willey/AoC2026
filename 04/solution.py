import os
from collections import Counter

def load_barcodes(filename="input.txt"):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_file_path = os.path.join(script_dir, filename)
    with open(data_file_path) as f:
        return [line.strip() for line in f if line.strip()]

def min_instruction_len(barcode: str) -> int:
    n = len(barcode)
    for k in range(1, n + 1):
        slot = [None] * k
        ok = True
        for i, ch in enumerate(barcode):
            if ch == "?":
                continue
            j = i % k
            if slot[j] is None:
                slot[j] = ch
            elif slot[j] != ch:
                ok = False
                break
        if ok:
            return k
    return n

def day4Part1(filename = "input.txt"):
    barcodes = load_barcodes(filename)
    return sum(min_instruction_len(barcode) for barcode in barcodes)


def day4Part2(filename = "input.txt"):
    barcode = "".join(load_barcodes(filename))
    return min_instruction_len(barcode)


if __name__ == '__main__':

    instructions = day4Part1()
    print(f"Part 1:  {instructions} instructions")

    instructions = day4Part2()
    print(f"Part 2:  {instructions} instructions")
