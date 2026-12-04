input = "input.txt"
# input = "sample-p1-1.txt"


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
    bar_codes = readInput(input)
    print(f"Barcodes read from input:\n{bar_codes}")

    instructionCount = 0
    for bar_code in bar_codes:
        if not bar_code:
            continue
        period, instructions = min_period(bar_code)
        printed = (instructions * (len(bar_code) // period + 1))[: len(bar_code)]
        print(f"{bar_code} -> {instructions} ({period}) prints {printed}")
        instructionCount += period

    print(f"Bar code count: {len(bar_codes)}")
    print(f"Instruction Count: {instructionCount}")


if __name__ == "__main__":
    main()
