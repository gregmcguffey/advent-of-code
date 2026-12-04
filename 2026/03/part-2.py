"""
Squares can be rotated now.

A standard square of size n will have corners:

(x,y), (x+n,y)
(x,y+n),(x+n,y+n)

A squares of size n, rotated by a factor of f will have
- upper left corner moved left by f
- upper right corner is moved down by f and to right by f
- lower left corner is moved up by f and to left by n-f
- lower right corner is moved down by f and right by f-2

Example

.#...
....#
.....
#....
...#.

The square has size (n) of 4
Rotated (f) by 1

Corners (x = row, y = col)
TL = (x, y) = (0, 1)
TR = (x + f, y + n - f) = (0 + 1, 1 + 4 - 1) = (1, 4)
BL = (x + n - f, y - f) = (0 + 4 - 1, 1 - 1) = (3, 0)
BR = () = () = (4, 3)


how to rotate a square

Start with unrotated square with origin point (a,b) and size n

TL = (a, b )
TR = (a, b + n)
BL = (a + n, b)
BR = (a + n, b + n)

Rotate by a factor (n)

TL = (a, b + f )
TR = (a + f, b + n - f)
BL = (a + n -f, b - f)
BR = (a + n + f, b + n - f)

try rotating one all the way around

n = 4
f = 0
. . . . . . . # . . . # . . . . . . . TL(0,7) TR(0,11)
. . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . .
. . . . . . . # . . . # . . . . . . . BL(4,7) BR(4,11)
. . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . .

n = 4
f = 1
. . . . . . . . # . . . . . . . . . . TL(0,8)
. . . . . . . . . . . # . . . . . . . TR(1,11)
. . . . . . . . . . . . . . . . . . .
. . . . . . . # . . . . . . . . . . . BL(3,7)
. . . . . . . . . . # . . . . . . . . BR(4,10)
. . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . .

n = 4
f = 2
. . . . . . . . . # . . . . . . . . . TL(0,9)
. . . . . . . . . . . . . . . . . . .
. . . . . . . # . . . # . . . . . . . BL(2,7) TR(2,11)
. . . . . . . . . . . . . . . . . . .
. . . . . . . . . # . . . . . . . . . BR(4,9)
. . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . .

n = 4
f = 3
. . . . . . . . . . # . . . . . . . . TL(0,10)
. . . . . . . # . . . . . . . . . . . BL(1,7)
. . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . # . . . . . . . TR(3,11)
. . . . . . . . # . . . . . . . . . . BR(4,8)
. . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . .

n = 4
f = 4
. . . . . . . # . . . # . . . . . . . Same as f=0
. . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . .
. . . . . . . # . . . # . . . . . . .
. . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . .

TL -> (0,7) -> (0,8) -> (0,9) -> (0,10)
TR -> (0,11) -> (1,11) -> (2,11) -> (3,11)
BL -> (4,7) -> (3,7) -> (2,7) -> (1,7)
BR -> (4,11) -> (4,10) -> (4,9) -> (4,8)

Rotation equations

TL: this is origin we start from (x,y)

TR:
  a = x + f
  b = y + n - f

BL:
  a = x + n - f
  b = y - f

BR:
  a = x + n
  b = y + n - 2f

"""

input = "input.txt"
# input = "sample-p2-1.txt"
# input = "sample-p2-2.txt"
# input = "sample-p2-3.txt"
# input = "sample-p2-3b.txt"
# input = "sample-p2-4.txt"
# input = "sample-p2-5.txt"
# input = "sample-p2-6.txt"
# input = "sample-p2-7.txt"
# input = "sample-p2-8.txt"


def readInput(filePath):
    # there is one line
    with open(filePath, "r") as file:
        return file.read().strip()


def checkCoord(coord, groundMap):
    x, y = coord

    # width is used to check y
    width = len(groundMap[0])

    # height is used to check x
    height = len(groundMap)

    return x >= 0 and x < height and y >= 0 and y < width


def findCellSquare(treeCoord, size, rotationFactor, groundMap):
    # TL (top left) is provided
    x, y = treeCoord
    f = rotationFactor
    n = size
    TR = (x + f, y + n - f)
    BL = (x + n - f, y - f)
    BR = (x + n, y + n - (2 * f))

    square = [TR, BL, BR]

    # check calculated coordinates
    isValid = all(map(lambda c: checkCoord(c, groundMap), square))
    return square if isValid else None


def checkForTree(coord, groundMap):
    x, y = coord
    ground = groundMap[x][y]
    return ground == "#"


# Given a cell with a tree, find all squares with this tree as the top-left corner
# Squares are defined as four trees forming the corners of a square in any rotation
def findSquares(treeCoord, groundMap):
    x, y = treeCoord
    height = len(groundMap)
    width = len(groundMap[0])

    # height is based only on available space to bottom of grid
    maxPossibleHeight = height - x

    # width is trickier because of rotations
    maxPossibleWidth = width
    maxSize = (
        maxPossibleHeight if maxPossibleHeight < maxPossibleWidth else maxPossibleWidth
    )
    if maxSize < 2:
        return None

    maxFactor = maxSize - 1

    squareCount = 0
    for size in range(1, maxSize + 1):
        for factor in range(size):
            possibleSquare = findCellSquare(
                treeCoord, size, rotationFactor=factor, groundMap=groundMap
            )
            if possibleSquare is None:
                continue

            # check that there are trees at these coordinates
            isFound = all(map(lambda c: checkForTree(c, groundMap), possibleSquare))
            # print(
            #     f"{'FND' if isFound else '***'} n={size}, f={factor}",
            #     possibleSquare,
            # )
            if isFound:
                squareCount += 1

    # print(f"square count for {treeCoord}: {squareCount}")
    return squareCount


def main():
    print(f"Reading input from: {input}")
    groundMap = readInput(input)
    groundMap = groundMap.split("\n")
    # print(f"Map read from input:\n{groundMap}")
    squareCount = 0

    # For every tree (#) check for every possible square
    # where it could be top right corner.
    for row in range(len(groundMap)):
        for col in range(len(groundMap[row])):
            if groundMap[row][col] == "#":
                # print(f"Found tree at ({row}, {col})")
                count = findSquares((row, col), groundMap)
                if count is not None:
                    squareCount += count

    print(f"Square Count: {squareCount}")


if __name__ == "__main__":
    main()
