def count_squares(grid):
    rows = len(grid)
    cols = len(grid[0])

    total_squares = 0

    for row in range(rows):
        for col in range(cols):

            # The top-left corner must contain a tree
            if grid[row][col] != "#":
                continue

            # Largest square that can fit from this position
            max_distance = min(
                rows - 1 - row,
                cols - 1 - col
            )

            for distance in range(1, max_distance + 1):

                # Check the other three corners
                if (
                    grid[row][col + distance] == "#"
                    and grid[row + distance][col] == "#"
                    and grid[row + distance][col + distance] == "#"
                ):
                    total_squares += 1

    return total_squares


# Read puzzle input
with open("input.txt") as file:
    grid = [line.strip() for line in file if line.strip()]

answer = count_squares(grid)

print("Total squares:", answer)
