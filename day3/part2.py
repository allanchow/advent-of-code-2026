# def count_squares(grid):
#     rows = len(grid)
#     cols = len(grid[0])

#     # Step 1: Collect all tree coordinates
#     trees = set()

#     for row in range(rows):
#         for col in range(cols):
#             if grid[row][col] == "#":
#                 trees.add((row, col))

#     # Step 2: Convert the set into a list
#     trees = list(trees)

#     total_squares = 0

#     # Step 3: Choose every possible pair of trees
#     for i in range(len(trees)):
#         for j in range(i + 1, len(trees)):

#             # Step 4: Calculate the vector A -> B
#             dr = trees[j][0] - trees[i][0]
#             dc = trees[j][1] - trees[i][1]

#             # Step 5: Try both 90-degree rotations
#             for new_dr, new_dc in [
#                 (-dc, dr),
#                 (dc, -dr)
#             ]:

#                 # Step 6: Calculate the other two corners
#                 c = (
#                     trees[j][0] + new_dr,
#                     trees[j][1] + new_dc
#                 )

#                 d = (
#                     trees[i][0] + new_dr,
#                     trees[i][1] + new_dc
#                 )

#                 # Step 7: Check whether both corners contain trees
#                 if c in trees and d in trees:
#                     total_squares += 1

#     # Step 8: Each square was counted four times
#     return total_squares // 4


# # Read puzzle input
# with open("input.txt") as file:
#     grid = [line.strip() for line in file if line.strip()]

# answer = count_squares(grid)

# print("Total squares:", answer)

## version 2

# def count_squares(grid):
#     rows = len(grid)
#     cols = len(grid[0])

#     # Step 1: Collect tree coordinates
#     tree_set = set()

#     for row in range(rows):
#         for col in range(cols):
#             if grid[row][col] == "#":
#                 tree_set.add((row, col))

#     # Keep a list for pair iteration
#     trees = list(tree_set)

#     total_squares = 0

#     # Step 2: Choose every possible pair
#     for i in range(len(trees)):
#         for j in range(i + 1, len(trees)):

#             # Step 3: Calculate vector A -> B
#             dr = trees[j][0] - trees[i][0]
#             dc = trees[j][1] - trees[i][1]

#             # Step 4: Rotate the vector both ways
#             for new_dr, new_dc in [
#                 (-dc, dr),
#                 (dc, -dr)
#             ]:

#                 # Step 5: Calculate the other two corners
#                 c = (
#                     trees[j][0] + new_dr,
#                     trees[j][1] + new_dc
#                 )

#                 d = (
#                     trees[i][0] + new_dr,
#                     trees[i][1] + new_dc
#                 )

#                 # Step 6: Check whether both corners are trees
#                 if c in tree_set and d in tree_set:
#                     total_squares += 1

#     # Each square is counted four times
#     return total_squares // 4


# with open("input.txt") as file:
#     grid = [line.strip() for line in file if line.strip()]

# answer = count_squares(grid)

# print("Total squares:", answer)

def count_squares(grid):
    rows = len(grid)
    cols = len(grid[0])

    # Step 1: Collect all tree coordinates
    tree_set = set()

    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == "#":
                tree_set.add((row, col))

    trees = list(tree_set)

    total_squares = 0

    # Step 2: Generate every unique pair of trees
    for i in range(len(trees)):
        for j in range(i + 1, len(trees)):

            a = trees[i]
            b = trees[j]

            # Step 3: Calculate vector A -> B
            dr = b[0] - a[0]
            dc = b[1] - a[1]

            # Step 4: Try both 90-degree rotations
            rotations = [
                (-dc, dr),
                (dc, -dr)
            ]

            for new_dr, new_dc in rotations:

                # Step 5: Calculate the remaining corners
                c = (b[0] + new_dr, b[1] + new_dc)
                d = (a[0] + new_dr, a[1] + new_dc)

                # Step 6: Check whether both corners contain trees
                if c in tree_set and d in tree_set:
                    total_squares += 1

    # Step 7: Correct duplicate counting
    return total_squares // 4


# Read puzzle input
with open("input.txt") as file:
    grid = [line.strip() for line in file if line.strip()]

answer = count_squares(grid)

print("Total squares:", answer)