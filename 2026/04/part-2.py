input = "input.txt"
# input = "sample-p1-1.txt"
# input = "sample-p2-1.txt"


def readInput(filePath):
    with open(filePath, "r") as file:
        return [line.strip() for line in file.readlines()]


def min_period(s):
    """Return (period, instructions) for the shortest valid instruction set."""
    n = len(s)
    for p in range(1, n + 1):
        seen = {}
        ok = True
        for i, c in enumerate(s):
            if c == "?":
                continue
            r = i % p
            if seen.setdefault(r, c) != c:
                ok = False
                break
        if ok:
            # Unconstrained positions can be any color; default to "r"
            instructions = "".join(seen.get(r, "r") for r in range(p))
            return p, instructions


def main():
    print(f"Reading input from: {input}")
    bar_code = "".join(readInput(input))
    # print(f"Bar code read from input:\n{bar_code}")

    instructionCount = 0
    if not bar_code:
        print("Bad input, no bar code")
        return

    period, instructions = min_period(bar_code)
    printed = (instructions * (len(bar_code) // period + 1))[: len(bar_code)]

    print("-" * 60)
    print("Original with wildcards")
    print("-" * 60)
    print(bar_code)

    print("-" * 60)
    print(f"Printed bar code")
    print("-" * 60)
    print(printed)
    print()
    print()

    instructionCount += period

    print(f"Min instructions:\n\n{instructions}\n")
    print(f"Bar code length: {len(bar_code)}")
    print(f"Instruction Count: {instructionCount}")


if __name__ == "__main__":
    main()
