def is_valid(barcode, k):
    pattern = ['?'] * k

    for i in range(len(barcode)):
        char = barcode[i]
        pattern_index = i % k

        if char == '?':
            continue

        if pattern[pattern_index] == '?':
            pattern[pattern_index] = char
        elif pattern[pattern_index] != char:
            return False

    return True


def find_min_instructions(barcode):
    for k in range(1, len(barcode) + 1):
        if is_valid(barcode, k):
            return k

    return len(barcode)


## part1
# def main():
#     total = 0

#     with open("input.txt", "r") as file:
#         barcodes = file.read().splitlines()

#     for barcode in barcodes:
#         if not barcode:
#             continue

#         result = find_min_instructions(barcode)
#         total += result

#         print(f"{barcode} -> {result}")

#     print(f"Part 1 answer: {total}")


# if __name__ == "__main__":
#     main()

## part2
def main():
    with open("input.txt", "r") as file:
        barcode = ''.join(file.read().split())

    print("Barcode length:", len(barcode))

    answer = find_min_instructions(barcode)

    print("Part 2 answer:", answer)


if __name__ == "__main__":
    main()