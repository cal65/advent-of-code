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
    return count_rotated_squares(grid)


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


def max_dim_rotated(i, j, n):
    max_vertical = i if i >= n - 1 - i else n - 1 - i
    max_horizontal = j if j <= n - 1 - j else n - 1 - j
    return min(max_vertical, max_horizontal)


def make_rotated_mini_grid(grid, i, j, k):
    mini = []
    for row_offset in range(k):
        row = []
        for column_offset in range(k):
            row_index = i - k // 2 + row_offset + column_offset
            column_index = j - k // 2 - row_offset + column_offset
            if not (0 <= row_index < len(grid) and 0 <= column_index < len(grid[0])):
                return []
            row.append(grid[row_index][column_index])
        mini.append("".join(row))
    return mini


def tuple_add(t1, t2):
    return tuple(t1[index] + t2[index] for index in range(len(t1)))


def get_rotated_corners(grid, i, j, k, n):
    if n < 1:
        raise ValueError("n must be greater than 0")

    corner_indices = [(i, j), (i, j + k), (i + k, j + k), (i + k, j)]
    offsets = [(n, 0), (0, n), (-n, 0), (0, -n)]
    corners_rotated = [
        tuple_add(corner, offset)
        for corner, offset in zip(corner_indices, offsets)
    ]
    corners = []
    for row, column in corners_rotated:
        if not (0 <= row < len(grid) and 0 <= column < len(grid[0])):
            return []
        corners.append(grid[row][column])
    return corners


def count_rotated_squares(grid):
    if not grid or not grid[0]:
        return 0

    height = len(grid)
    width = len(grid[0])
    square_count = 0

    for top in range(height):
        for left in range(width):
            if grid[top][left] != "#":
                continue

            max_radius = min(top, height - 1 - top, left, width - 1 - left)
            for radius in range(1, max_radius + 1):
                corners = (
                    (top - radius, left),
                    (top, left + radius),
                    (top + radius, left),
                    (top, left - radius),
                )
                if all(grid[row][column] == "#" for row, column in corners):
                    square_count += 1

    return square_count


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