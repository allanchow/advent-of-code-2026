
colors = "roygbv"

# Block A: Read input
with open("input.txt") as f:
    instructions = f.read().strip()

# Block B: Frequency counting
frequency = {
    "r": 0,
    "o": 0,
    "y": 0,
    "g": 0,
    "b": 0,
    "v": 0
}

for color in instructions:
    frequency[color] += 1

# Block C: Initialize Robot
current_position = 0
total_distance = 0

# Block D: Greedy Algorithm
while sum(frequency.values()) > 0:

    best_color = None
    best_distance = -1

    for color in colors:

        if frequency[color] > 0:

            target_position = colors.index(color)

            distance = (
                target_position - current_position
            ) % 6

            if distance == 0:
                distance = 6

            if distance > best_distance:
                best_distance = distance
                best_color = color

    total_distance += best_distance

    current_position = colors.index(best_color)

    frequency[best_color] -= 1

print("Part 2:", total_distance)
