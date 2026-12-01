def readInput(filePath):
    with open(filePath, "r") as file:
        return [line.strip() for line in file.readlines()]

def main():
    inputLines = readInput("input.txt")

    uniqueValues = {}

    for line in inputLines:
        currentValue = int(line)

        if currentValue not in uniqueValues:
            uniqueValues[currentValue] = 1
        else:
            uniqueValues[currentValue] += 1

    # order it by max repeats
    sortedValues = dict(sorted(uniqueValues.items(), key=lambda item: item[1]))
    print(f"Final value: {sortedValues}")

    # get bottom three
    bottomThree = list(sortedValues.items())[:3]
    print(f"Bottom three: {bottomThree}")

    # product the keys of the bottom three
    bottomThreeProduct = 1
    for value, count in bottomThree:
        bottomThreeProduct *= value
    print(f"Product of bottom three: {bottomThreeProduct}")


if __name__ == "__main__":
    main()