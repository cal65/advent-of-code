from pathlib import Path
import sys
import math
import re
import itertools
from functools import partial

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "2025"))
from utils import read_input

def a(display, x):
    if display == 0:
        return x
    new = str(display)+ str(x)
    return int(new)

def star(display, x):
    return display * x

def slash(display, x):
    return display // x

def arrow(display, x, y):
    display_str = str(display)
    new_display_str = display_str.replace(str(x), str(y))
    return int(new_display_str)

def octal(display):
    octal_val = oct(int(display))[2:]
    return int(octal_val)

def backspace(display):
    display_str = str(display)
    if len(display_str) == 1:
        return 0
    return int(display_str[:-1])


def create_functions(text):
    raws = text.split(" ")
    funcs = []
    for raw in raws:
        if "*" in raw:
            arg = re.search(r'\d+', raw).group()
            arg = int(arg)
            func = partial(star, x=arg)
        elif "/" in raw:
            arg = re.search(r'\d+', raw).group()
            arg = int(arg)
            func = partial(slash, x=arg)
        elif "->" in raw:
            args = re.findall(r'\d+', raw)
            func = partial(arrow, x=int(args[0]), y=int(args[1]))
        elif "oct" in raw:
            func = octal
        elif "bksp" in raw:
            func = backspace
        else:
            arg = re.search(r'\d+', raw).group()
            arg = int(arg)
            func = partial(a, x=arg)
        funcs.append(func)
    return funcs

def run_through_functions(function_list):
    total_set = set()
    for perm in itertools.product(function_list, repeat=3):
        val = 0
        for fn in perm:
            val = fn(val)
            if val == 981:
                print(perm)
        total_set.add(val)
    return total_set

test_raw = "[9] [*9] [/2] [1->9] [oct] [bksp]"
test_total = run_through_functions(create_functions(test_raw))
print(sum(test_total) == 4268)


if __name__ == "__main__":
    input_path = ROOT / "2026" / "day5.txt"
    raws = read_input(input_path)
    advent_functions  = create_functions(raws)
    total_set = run_through_functions(advent_functions)
    print(sum(total_set))