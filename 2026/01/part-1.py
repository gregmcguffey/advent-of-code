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
    sortedValues = dict(sorted(uniqueValues.items(), key=lambda item: item[1], reverse=True))
    print(f"Final value: {sortedValues}")

    # get top three
    topThree = list(sortedValues.items())[:3]
    print(f"Top three: {topThree}")

    # product the keys of the top three
    topThreeProduct = 1
    for value, count in topThree:
        topThreeProduct *= value
    print(f"Product of top three: {topThreeProduct}")


if __name__ == "__main__":
    main()
