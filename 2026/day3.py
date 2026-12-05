from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "2025"))
from utils import read_input


def solve_day3(file_path):
    grid = read_input(file_path).splitlines()
    return count_squares(grid)


def solve_day3_part2(file_path):
    grid = read_input(file_path).splitlines()
    return count_squares(grid) + count_rotated_squares(grid)


def count_squares(grid):
    if not grid or not grid[0]:
        return 0

    height = len(grid)
    width = len(grid[0])
    square_count = 0

    for top in range(height):
        for left in range(width):
            if grid[top][left] != "#":
                continue

            max_side = min(height - top, width - left)
            for side in range(2, max_side + 1):
                if detect_square(make_mini_grid(grid, top, left, side)):
                    square_count += 1

    return square_count


def detect_square(grid):
    if len(grid) < 2 or len(grid[0]) < 2:
        return False

    height = len(grid)
    width = len(grid[0])
    return all(
        grid[row][column] == "#"
        for row, column in (
            (0, 0),
            (0, width - 1),
            (height - 1, 0),
            (height - 1, width - 1),
        )
    )


def max_dim(i, j, n):
    return min(n - i, n - j)


def detect_trees(row):
    return [i for i, square in enumerate(row) if square == "#"]


def make_mini_grid(grid, i, j, k):
    return [row[j:j + k] for row in grid[i:i + k]]


def count_rotated_squares(grid):
    from itertools import combinations

    trees = {
        (row, column)
        for row, line in enumerate(grid)
        for column, cell in enumerate(line)
        if cell == "#"
    }
    squares = set()

    for (row1, column1), (row2, column2) in combinations(trees, 2):
        row_delta = row2 - row1
        column_delta = column2 - column1
        if row_delta == 0 or column_delta == 0:
            continue

        for direction in (-1, 1):
            third = (row1 - direction * column_delta,
                     column1 + direction * row_delta)
            fourth = (row2 - direction * column_delta,
                      column2 + direction * row_delta)
            if third in trees and fourth in trees:
                squares.add(frozenset((
                    (row1, column1),
                    (row2, column2),
                    third,
                    fourth,
                )))

    return len(squares)


test_grid0 = ["#..#", ".##.", ".##.", "#..#"]
test_grid1 = ["#.#.#", ".....", "#.#.#", ".....", "#.#.#"]
test_grid2 = ["#####", "#####", "#####", "#####", "#####"]
test_grid3 = [
    "#..#..#",
    ".......",
    ".......",
    "#..#..#",
    ".......",
    ".......",
    "#..#..#",
]
test_grid4 = ["#######"] * 7


if __name__ == "__main__":
    input_path = ROOT / "2026" / "day3.txt"
    if input_path.exists():
        print(solve_day3(input_path))
        print(solve_day3_part2(input_path))