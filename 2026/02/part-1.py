def readInput(filePath):
    # there is one line
    with open(filePath, "r") as file:
        return file.read().strip()


def getDistance(currentColor, nextColor):
    if nextColor == currentColor:
        return 6
    # the order twice to handle wrap-around
    colorRef = "roygbvroygbv"
    currentIndex = colorRef.index(currentColor)
    nextIndex = colorRef.index(nextColor, currentIndex)
    return nextIndex - currentIndex


def main():
    instructions = readInput("input.txt")

    totalDistance = 0
    # loop through each character in the line with the initial starting color being red.
    currentColor = "r"
    for i in range(len(instructions)):
        nextColor = instructions[i]
        distance = getDistance(currentColor, nextColor)
        totalDistance += distance
        # print(
        #     f"Current color: {currentColor}, Next color: {nextColor}, Distance: {distance}, TotalDistance: {totalDistance}"
        # )
        currentColor = nextColor
    print(f"Total distance: {totalDistance}")


if __name__ == "__main__":
    main()
