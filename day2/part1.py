colors = "roygbv"

with open("input.txt", "r") as file:
    program = file.read().strip()

current_position = 0
total_distance = 0

for instruction in program:
    target_position = colors.index(instruction)

    distance = (target_position - current_position) % 6

    if distance == 0:
        distance = 6

    total_distance += distance

    current_position = target_position

print("Part 1:", total_distance)