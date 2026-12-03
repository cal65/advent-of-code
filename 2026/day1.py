from utils import *
import pandas as pd
import numpy as np
import math


def solve_day1(file_path):
    num = pd.read_table(file_path, header=None)
    values = num.value_counts()
    values_parsed = parse_value_count(values)
    top3 = values_parsed[:3]
    return math.prod(top3)

def parse_value_count(values):
    values_raw = list(values.index)
    values_parsed = [i[0] for i in values_raw]
    return values_parsed

test_array = ['two1nine', 'eight2three', 'abc1two3xyz',
              'x2one3four', '4nine8seven2', 'z1eight234', '7pqrstsixteen']

numbers = ['one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine']
dict_numbers = {n: i+1 for i, n in enumerate(numbers)}

def parse_numbers_part2(text):
    nchar = len(text)
    for n in range(3, nchar):
        for num in numbers:
            if num in text[:n]:
                text = text.replace(num, str(dict_numbers[num]), 1)
                break
            else:
                continue
            break
        for num in numbers:
            if num in text[-n:]:
                text = text.replace(num, str(dict_numbers[num]), 1)
                break
            break
    return text

def solve_day1_part2(file_path):
    num = pd.read_table(file_path, header=None)
    values = num.value_counts()
    values_parsed = parse_value_count(values)
    top3 = values_parsed[-3:]
    return math.prod(top3)

if __name__ == "__main__":
    print(solve_day1('day1.txt'))
    print(solve_day1_part2('day1.txt'))