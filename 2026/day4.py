from pathlib import Path
import sys
import math


ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "2025"))
from utils import read_input

def count_instructions(barcode_list):
    if all(barcode_list) == "?":
        return 1
    n = len(barcode_list)
    n2 = math.ceil(n/2)
    first_half = barcode_list[:n2]

    return

def solves_barcode(barcode_snippets):
    n_snippets = len(barcode_snippets)
    n = len(barcode_snippets[0])
    for i in range(n):
        code_set = set()
        for j in range(n_snippets):
            snippet = barcode_snippets[j]
            if len(snippet) >= (i + 1):
                code_set.add(snippet[i])
            code_set.discard("?")
            if len(code_set) > 1:
                return False
    return True

def divide_by_m(barcode_list, m):
    mmax = math.ceil(len(barcode_list) / m)
    chunks = [barcode_list[i: i+m] for i in range(0, len(barcode_list), m)]
    return chunks

test_barcodes = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???", "rgbrgbrgbr?q"]

test_answer = [3, 2, 5, 4, 1, 1]

for barcode in test_barcodes:
    for i in range(1, len(barcode)):
        if solves_barcode(divide_by_m(list(barcode), i)):
            print(i)
            break

def solve_day4(barcodes):
    count = 0
    for barcode in barcodes:
        for i in range(1, len(barcode)+1):
            if solves_barcode(divide_by_m(list(barcode), i)):
                count += i
                break
    return count

def solve_day4part2(barcode):
    for i in range(1, len(barcode)+1):
        if solves_barcode(divide_by_m(list(barcode), i)):
            return i
    return 0

if __name__ == "__main__":
    input_path = ROOT / "2026" / "day4.txt"
    if input_path.exists():
        barcodes = read_input(input_path).splitlines()
        print(solve_day4(barcodes))
        barcode = "".join(barcodes)
        print(solve_day4part2(barcode))