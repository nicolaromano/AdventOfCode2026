import numpy as np
from pprint import pprint

f = open("input")

lines = f.readlines()

map = np.empty((len(lines[0]), len(lines)), dtype="str")

for i, l in enumerate(lines):
    map[i,] = list(l.strip())


def count_squares(map:np.ndarray) -> int:
    trees = np.where(map == "#")
    n_squares = 0

    for i in range(len(trees[0])):
        # Find the position of all the trees in this line
        tree_in_line = trees[1][trees[0] == trees[0][i]]
        if len(tree_in_line) > 1:  # Need at least 2!
            distances = tree_in_line - trees[1][i]
            # Remove the tree itself and anything on the left
            distances = distances[distances > 0]

            for d in distances:
                row, col = trees[0][i], trees[1][i]
                if row+d >= map.shape[0] or col+d >= map.shape[1]:
                    continue

                # Check if there is a tree below at the same distance and one on the bottom-right corner
                if map[row+d, col] == '#' and map[row+d, col+d] == '#':
                    n_squares += 1
            # print(f"Tree: {i} - trees in row: {tree_in_line} - {distances=}")
        # else:
        #     print(f"Not enough trees in row {i}")

    return n_squares

# PART 1

# TEST CASES
test_30_sq = np.array([['#', '#', '#', '#', '#'],
                ['#', '#', '#', '#', '#'],
                ['#', '#', '#', '#', '#'],
                ['#', '#', '#', '#', '#'],
                ['#', '#', '#', '#', '#']])

test_2_sq = np.array([['.', '#', '#', '.', '.'],
                ['.', '#', '#', '.', '#'],
                ['.', '.', '.', '.', '.'],
                ['#', '.', '#', '#', '.'],
                ['.', '.', '#', '#', '.']])

test_5_sq = np.array([['#', '.', '#', '.', '#'],
                ['.', '.', '.', '.', '.'],
                ['#', '.', '#', '.', '#'],
                ['.', '.', '.', '.', '.'],
                ['#', '.', '#', '.', '#']])

assert(count_squares(test_2_sq) == 2)
assert(count_squares(test_5_sq) == 5)
assert(count_squares(test_30_sq) == 30)

print(count_squares(map))

# PART 2

test_196_rot_sq = np.array([['#','#','#','#','#','#','#'],
['#','#','#','#','#','#','#'],
['#','#','#','#','#','#','#'],
['#','#','#','#','#','#','#'],
['#','#','#','#','#','#','#'],
['#','#','#','#','#','#','#'],
['#','#','#','#','#','#','#']])

test_5_rot_sq = np.array([['#','.','#','#','#'],
['.','#','#','.','#'],
['#','#','.','#','#'],
['.','#','.','#','.'],
['.','#','#','.','#']])

# map = test_30_sq    

def count_rotated_squares(map:np.ndarray) -> int:
    trees = np.where(map == "#")
    n_squares = 0
    
    # np.where returns separate row and column arrays; combine them into (row, col) pairs.
    trees_coord = np.argwhere(map == "#")
    
    for i in range(trees_coord.shape[0]):
        for j in np.arange(i+1, trees_coord.shape[0]):
            row_1, col_1 = trees_coord[i]
            row_2, col_2 = trees_coord[j]

            row_dist = row_2 - row_1
            col_dist = col_2 - col_1
                   
            if  (row_1 + col_dist) >= map.shape[0] or (col_1 - row_dist) >= map.shape[1] or \
                (row_2 + col_dist) >= map.shape[0] or (col_2 - row_dist) >= map.shape[1] or \
                (row_1 + col_dist) < 0 or (col_1 - row_dist) < 0 or \
                (row_2 + col_dist) < 0 or (col_2 - row_dist) < 0:
                continue
          
            if map[row_1 + col_dist, col_1 - row_dist] == '#' and map[row_2 + col_dist, col_2 - row_dist] == '#':
                n_squares += 1
            # print(f"Tree: {i} - trees in row: {tree_in_line} - {distances=}")
        # else:
        #     print(f"Not enough trees in row {i}")

    return n_squares // 2

assert(count_rotated_squares(test_196_rot_sq) == 196)
assert(count_rotated_squares(test_5_rot_sq) == 5)

print(count_rotated_squares(map))