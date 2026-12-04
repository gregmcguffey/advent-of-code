input = "input.txt"
# input = "sample-1.txt"
# input = "sample-2.txt"
# input = "sample-3.txt"
# input = "sample-4.txt"
# input = "sample-5.txt"
# input = "sample-6.txt"
# input = "sample-7.txt"
# input = "sample-8.txt"
# input = "sample-9.txt"
# input = "sample-10.txt"


def readInput(filePath):
    # there is one line
    with open(filePath, "r") as file:
        return file.read().strip()


def main():
    print(f"Reading input from: {input}")
    map = readInput(input)
    map = map.split("\n")
    squareCount = 0

    # For every tree (#)
    # - check in row for next tree
    # - count length between trees
    # - check that length down the column for a tree
    # - if there is one, it's a square and increment count
    # - Then continue checking for the next tree in the row, then down, the increment
    for row in range(len(map)):
        for col in range(len(map[row])):
            if map[row][col] == "#":
                # Check for next tree in the row
                for next_col in range(col + 1, len(map[row])):
                    if map[row][next_col] == "#":
                        length = next_col - col
                        # Check down the column for a tree at the same length
                        if (
                            row + length < len(map)
                            and map[row + length][col] == "#"
                            and map[row + length][next_col] == "#"
                        ):
                            squareCount += 1

    print(f"Square Count: {squareCount}")


if __name__ == "__main__":
    main()
