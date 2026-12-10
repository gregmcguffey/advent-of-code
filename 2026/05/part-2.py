from itertools import product
import math

input = "input.txt"
# input = "sample-p1-1.txt"


def readInput(filePath):
    with open(filePath, "r") as file:
        all_buttons = file.read().strip()
        return all_buttons.split(" ")


def processButton(button, display):
    new_display = display

    # Button executors
    button_executors = [
        {
            "name": "multiplier",
            "predicate": lambda button: button.startswith("*"),
            "parse": lambda button, current_display: (
                current_display if current_display else "0",
                [button[1:]],
            ),
            "action": lambda current_display, values: str(
                int(current_display) * int(values[0])
            ),
        },
        {
            "name": "number",
            "predicate": lambda button: button.isdigit(),
            "parse": lambda button, current_display: (
                current_display if current_display else "0",
                [button],
            ),
            "action": lambda current_display, values: (
                current_display + values[0] if current_display != "0" else values[0]
            ),
        },
        {
            "name": "divider",
            "predicate": lambda button: button.startswith("/"),
            "parse": lambda button, current_display: (
                current_display if current_display else "0",
                [button[1:]],
            ),
            "action": lambda current_display, values: str(
                int(current_display) // int(values[0])
            ),
        },
        {
            "name": "replacer",
            "predicate": lambda button: "->" in button,
            "parse": lambda button, current_display: (
                current_display if current_display else "0",
                button.split("->"),
            ),
            "action": lambda current_display, values: current_display.replace(
                values[0], values[1]
            ),
        },
        {
            "name": "toOctal",
            "predicate": lambda button: button == "oct",
            "parse": lambda button, current_display: (
                current_display if current_display else "0",
                [None],
            ),
            "action": lambda current_display, values: str(
                oct(int(current_display))[2:]
            ),
        },
        {
            "name": "backspace",
            "predicate": lambda button: button == "bksp",
            "parse": lambda button, current_display: (
                current_display if current_display else "0",
                [None],
            ),
            "action": lambda current_display, values: (
                current_display[:-1] if len(current_display) > 1 else "0"
            ),
        },
    ]

    executor = next((e for e in button_executors if e["predicate"](button)), None)
    if executor:
        safe_display, values = executor["parse"](button, display)
        # print(f"Safe display: {safe_display}, Values: {values}")
        propose_new_display = executor["action"](safe_display, values)
        if len(propose_new_display) > 4:
            new_display = display
        else:
            new_display = propose_new_display
        # print(f"### New display: {new_display}")
    else:
        raise Exception(f"No executor found for button: {button}")

    return new_display


def main():
    print(f"Reading input from: {input}")
    buttons = readInput(input)
    button_count = len(buttons)
    # print(f"Buttons read from input:\n{buttons}")

    # Build a tree of all possible values. Starting with 0, apply each button
    # and store new unique results. Then for those results, for each apply all the buttons
    # and store new unique results. Repeat until no new unique results are found.
    unique_displays = set()
    found_everything = False
    current_displays = set(["0"])
    while not found_everything:
        new_displays = set()
        for display in current_displays:
            for button in buttons:
                button = button.strip("[]")
                new_display = processButton(button, display)
                new_displays.add(new_display)
        if new_displays.issubset(current_displays):
            found_everything = True
        current_displays.update(new_displays)
        unique_displays.update(new_displays)

    answer = sum(int(display) for display in unique_displays)
    print(f"Answer: {answer}")


if __name__ == "__main__":
    main()
