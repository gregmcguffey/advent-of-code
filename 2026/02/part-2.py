# the order twice to handle wrap-around
colorRef = "roygbv"
input = "input.txt"
# input = "small-input.txt"
# input = 1
# input = 2
# input = 3
# input = 4

# the order twice to handle wrap-around
colorRef = "roygbvroygbv"


def readInput(filePath):
    # there is one line
    with open(filePath, "r") as file:
        return file.read().strip()


def getInput(id):
    if isinstance(id, str):
        return readInput(id)
    elif id == 1:
        return "rybryb"  # 32
    elif id == 2:
        return "vrvbvg"  # 33
    elif id == 3:
        return "groovyyoyo"  # 55
    elif id == 4:
        return "roygbvroygbvroygbv"  # 103
    else:
        return ""


def getDistance(currentColor, nextColor):
    if nextColor == currentColor:
        return 6
    currentIndex = colorRef.index(currentColor)
    nextIndex = colorRef.index(nextColor, currentIndex)
    return nextIndex - currentIndex


def getMaxDistanceColor(currentColor, uniqueColors):
    maxDistance = 0
    nextColor = None
    for color in uniqueColors:
        if color == currentColor:
            continue
        distance = getDistance(currentColor, color)
        if distance > maxDistance:
            maxDistance = distance
            nextColor = color
    return nextColor


def main():
    instructions = getInput(input)

    # identify the unique colors in order in the instructions
    uniqueColors = ""
    for color in instructions:
        if color not in uniqueColors:
            uniqueColors += color
    print(f"Unique colors: {uniqueColors}")

    # Determine the order of colors to get max distance, we start with red
    currentColor = "r"  # start with red, but it isn't an instruction
    orderedColors = currentColor
    while len(orderedColors) < len(uniqueColors):
        nextColor = getMaxDistanceColor(currentColor, uniqueColors)
        if nextColor is None:
            break
        orderedColors += nextColor
        currentColor = nextColor
    print(f"Ordered colors: {orderedColors}")

    newInstructions = ""
    # Build new instructions based on the ordered colors
    for color in orderedColors:
        colorCount = instructions.count(color)
        newInstructions += color * colorCount
        instructions = instructions.replace(color, "")
    print(f"New instructions: {newInstructions}")

    totalDistance = 0
    currentColor = "r"
    for i in range(len(newInstructions)):
        nextColor = newInstructions[i]
        distance = getDistance(currentColor, nextColor)
        totalDistance += distance
        # print(
        #     f"Current color: {currentColor}, Next color: {nextColor}, Distance: {distance}, TotalDistance: {totalDistance}"
        # )
        currentColor = nextColor
    print(f"Total distance: {totalDistance}")


if __name__ == "__main__":
    main()
