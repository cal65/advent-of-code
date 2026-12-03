from utils import *
import numpy as np
from functools import reduce
from typing import List

test_data = ["3-5",
"10-14",
"16-20",
"12-18",
'',
"1", "5", "8",
"11",
"17",
"32"]
expected_answer = 3
expected_answer_b = 14

def solve_part_a(input_data):
    ranges, ingredients = parse_input(input_data)
    range_list = parse_fresh_ranges(ranges)
    ingredients_num = [int(n) for n in ingredients]
    fresh_ingredients = [in_ranges(val=ingredient, ranges=range_list) for ingredient in ingredients_num]
    return sum(fresh_ingredients)

def solve_part_b(input_data):
    ranges, ingredients = parse_input(input_data)
    range_list = parse_fresh_ranges(ranges)
    fresh_lists = [range_list[0]]
    for range in range_list[1:]:
        fresh_lists = compare_new_range(fresh_lists, range)
    len_list = sum([single_list_len(li) for li in fresh_lists])
    return len_list

def parse_input(input_data):
    split_indices = [i for i, v in enumerate(input_data) if len(v) == 0]
    split_index = split_indices[0]
    ranges = input_data[:split_index]
    ingredients = input_data[split_index + 1:]
    return ranges, ingredients

def parse_fresh_ranges(ranges):
    range_lists = [parse_single_range(range) for range in ranges]
    # return set().union(*range_lists)
    return range_lists

def parse_single_range(range):
    range_list = range.split('-')
    range_num = [int(r) for r in range_list]
    return range_num


def in_range(val, range):
    low = range[0]
    high = range[1]
    return val >= low and val <= high

def in_ranges(val, ranges):
    fresh = False
    for range in ranges:
        if in_range(val, range):
            return True
    return fresh

def compare_ranges(range_list, new_range, i=0):
    """
    There should be 3 cases
    a1 < a2 and b1 > b2, return outer set
    """
    range1 = range_list.pop(i)
    a1 = range1[0]
    b1 = range1[1]
    a2 = new_range[0]
    b2 = new_range[1]
    if a1 == a2 and b1 == b2:
        return [[a1, b1]] + range_list
    elif a1 <= a2 and b1 >= b2:
        # 3-7, 4-5
        return [[a1, b1]] + range_list
    elif a1 <= a2 and b1 < b2:
        # 3-7, 4- 10
        if b1 < a2:
            # 3-7, 9-10
            return [[a1, b1], [a2, b2]] + range_list
        return [[a1, b2]] + range_list
    elif a1 > a2 and b1 >= b2:
        if b2 < a1:
            # 3-7, 1-2
            return [[a1, b1], [a2, b2]] + range_list
        # 3-7, 2-5
        else:
            return [[a2, b1]] + range_list
    else:
        return [[a1, b1], [a2, b2]] + range_list

def compare_new_range(range_list: List[List], new_range: List):
    for i in range(len(range_list)):
        range_list = compare_ranges(range_list, new_range, i)
    return range_list

def single_list_len(range_: List):
    return range_[1] - range_[0] + 1


def test_part_a(input_data, expected_answer):
    return solve_part_a(input_data) == expected_answer

def test_part_b(input_data, expected_answer):
    return solve_part_b(input_data) == expected_answer


if __name__ == "__main__":
    input_data = read_lines("day5.txt")
    print(test_part_a(test_data, expected_answer))
    answer = solve_part_a(input_data)
    print(answer)
    print("**Part B**")
    print(test_part_b(test_data, expected_answer_b))
    print(solve_part_b(test_data))
    answer_part_b = solve_part_b(input_data)
    print(answer_part_b)
