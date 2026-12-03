from utils import *
import pandas as pd
import numpy as np
import math


def solve_day2(file_path):
    letters = pd.read_table(file_path, header=None)[0].values[0]
    waypoints_real = "roygbv"*1000
    return travel_all(waypoints_real, letters)

def travel_all(values, letters):
    total = 0
    # get rid of first one
    values = values[1:]
    for letter in letters:
        total += travel(values[total:], letter)
    return total

def travel(waypoints, letter):
    for i, waypoint in enumerate(waypoints):
        if letter == waypoint:
            return i + 1
    return 0

def rearrange_one(waypoints, letters_list):
    for i in range(5):
        match_letter = waypoints[-i]
        try:
            letters_list.remove(match_letter)
            return match_letter, letters_list
        except:
            next

def rotate_roygbv(i):
    word = "roygbv"
    return word[i:] + word[:i]

def rearrange_all(letters):
    letters_list = list(letters)
    rearranged_list = []
    color_index = 0
    while len(letters_list) > 0:
        waypoints = rotate_roygbv(color_index)
        match_letter, letters_list = rearrange_one(waypoints, letters_list)
        color_index = waypoints.index(match_letter)
        rearranged_list.append(match_letter)
    return "".join(rearranged_list)


waypoint_test = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"

test_vals = ["roygbv", "vbgyor", "vvvvvv"]
test_part2 = "rybryb"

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

def solve_day2_part2(file_path):
    letters = pd.read_table(file_path, header=None)[0].values[0]
    rearranged_letters = rearrange_all(letters)
    waypoints_real = "roygbv"*1000
    return travel_all(waypoints_real, rearranged_letters)

if __name__ == "__main__":
    print(solve_day2('day2.txt'))
    print(solve_day2_part2('day2.txt'))