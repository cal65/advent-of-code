from utils import *
import pandas as pd
import numpy as np
import math


def solve_day3(file_path):
    input_raw = read_input(file_path)
    grid = input_raw.split("\n")
    return count_squares(grid)

def count_squares(grid):
    square_count = 0
    for i, row in enumerate(grid):
        trees = detect_trees(row)
        for j in trees:
            max_val = max_dim(i, j, len(grid))
            for k in range(1, max_val):
                minigrid = make_mini_grid(grid, i, j, k+1)
                square_count += detect_square(minigrid)

    return square_count

def detect_square(grid):
    if len(grid) == 1:
        return False
    corners = [grid[0][0], grid[0][-1], grid[-1][0], grid[-1][-1]]
    for corner in corners:
        if corner != "#":
            return False
    return True

def max_dim(i, j, n):
    return min((n-i), (n-j))

def detect_trees(row):
    return [i for i, square in enumerate(row) if square == "#"]

def make_mini_grid(grid, i, j, k):
    mini = []
    for val in range(k):
        mini.append(grid[i+val][j : (j+k)])
    return mini

def max_dim_rotated(i, j, n):
    max_k_bottom = (n-1-i) // 2
    max_k_left = j
    max_k_right = (n-j - 1)
    return min(max_k_bottom, max_k_left, max_k_right)

def make_rotated_mini_grid(grid, i, j, k):
    mini = []
    for val in range(k):
        # [(0,3), (1,4), (2,5), (3,6)]
        # [(1,2), (2,3), (3,4), (4,5)]
        row = [grid[(i+val) +k_sub][(j-val) +k_sub] for k_sub in range(k)]
        mini.append("".join(row))
    return mini


def tuple_add(t1, t2):
    return tuple(map(lambda x, y: x + y, t1, t2))

def get_rotated_corners(grid, i, j, k, n):
    # n is rotation amount
    if ! n >= 1:
        raise ValueError(f"n must be greater than 1")

    corner_indices = [(i, j), (i, j+k), (i+k, j+k), (i+k, j)]
    cr1 = tuple_add(corner_indices[0], (n, 0))
    cr2 = tuple_add(corner_indices[1], (0, n))
    cr3 = tuple_add(corner_indices[2], (-n, 0))
    cr4 = tuple_add(corner_indices[3], (0, -n))
    corners_rotated = [cr1, cr2, cr3, c4]
    grid_corners_rotated = [grid[x][y] for (x,y) in corners_rotated]
    return grid_corners_rotated


def count_rotated_squares(grid):
    square_count = 0
    for i, row in enumerate(grid):
        trees = detect_trees(row)
        for j in trees:
            max_val = max_dim_rotated(i, j, len(grid))
            if max_val < 1:
                continue
            print((i, j, max_val))
            for k in range(1, max_val+1):
                minigrid = make_rotated_mini_grid(grid, i, j, k+1)
                square_count += detect_square(minigrid)
    return square_count

test_grid0 = ["#..#", ".##.",".##.", "#..#"]
count_squares(test_grid0)

test_grid1 = ["#.#.#", ".....", "#.#.#", ".....", "#.#.#"]
count_squares(test_grid1)
test_grid2 = ["#####", "#####", "#####", "#####", "#####"]
count_squares(test_grid2)


test_grid3 = ["#..#..#", ".......", ".......",
"#..#..#", ".......", ".......", "#..#..#"]
count_rotated_squares(test_grid3)
test_grid4 = ["#######"] * len("#######")
count_rotated_squares(test_grid4)
count_squares(test_grid4)



def solve_day2_part2(file_path):
    letters = pd.read_table(file_path, header=None)[0].values[0]
    rearranged_letters = rearrange_all(letters)
    waypoints_real = "roygbv"*1000
    return travel_all(waypoints_real, rearranged_letters)

if __name__ == "__main__":
    print(solve_day3('day3.txt'))
    print(solve_day2_part2('day3.txt'))