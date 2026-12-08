from itertools import product
import math

# input = "input.txt"
input = "sample-p1-1.txt"


def readInput(filePath):
    with open(filePath, "r") as file:
        all_buttons = file.read().strip()
        return all_buttons.split(" ")


def processButton(button, display):
    # Placeholder for processing a single button
    # Implement the logic to simulate the microwave's behavior with the given button
    # print(f"Processing button: {button}")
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
            "action": lambda save_display, values: (
                save_display[:-1] if len(save_display) > 1 else "0"
            ),
        },
    ]

    executor = next((e for e in button_executors if e["predicate"](button)), None)
    if executor:
        safe_display, values = executor["parse"](button, display)
        # print(f"Safe display: {safe_display}, Values: {values}")
        new_display = executor["action"](safe_display, values)
        # print(f"### New display: {new_display}")
    else:
        raise Exception(f"No executor found for button: {button}")

    return new_display


def processButtonCombination(button_combination):
    # Remove brackets
    button_combination = [b.strip("[]") for b in button_combination]
    # print(f"Processed button combination: {button_combination}")

    display = None

    # process each command
    for button in button_combination:
        display = processButton(button, display)
        # print(f"new display: {display}")
    return display


def main():
    print(f"Reading input from: {input}")
    buttons = readInput(input)
    button_count = len(buttons)
    print(f"Buttons read from input:\n{buttons}")

    # all combinations (order doesn't matter) with up to 3 button pushes
    combinations_2_buttons = list(product(buttons, repeat=2))
    print(f"2 Button combination count: {len(combinations_2_buttons)}")

    combinations_3_buttons = list(product(buttons, repeat=3))
    # print("All button combinations")
    for button in combinations_3_buttons:
        # print(f"  {button}")
        pass
    print(f"3 Button combination count: {len(combinations_3_buttons)}")

    # Process each combination, then gather unique displays, track
    # what combination produced it
    unique_displays = {}  # key: display, value: list of combinations that produced it
    # for button in buttons:
    #     result = processButtonCombination([button])
    #     if result not in unique_displays:
    #         unique_displays[result] = []
    #     unique_displays[result].append([button])
    #     # print(f"Result for 1 button combination {button}: {result}")

    # for combination in combinations_2_buttons:
    #     result = processButtonCombination(combination)
    #     if result not in unique_displays:
    #         unique_displays[result] = []
    #     unique_displays[result].append(combination)
    #     # print(f"Result for 2 button combination {combination}: {result}")

    for combination in combinations_3_buttons:
        result = processButtonCombination(combination)
        if result not in unique_displays:
            unique_displays[result] = []
        unique_displays[result].append(combination)
        print(f"Result for button combination {combination}: {result}")

    sorted_displays = sorted(unique_displays.items())
    for display, combinations in sorted_displays:
        # print(f"Display: {display}, Combinations: {combinations}")
        print(f"Display: {display}")

    # answer is sum of unique display values
    answer = sum(int(display) for display in unique_displays)
    print(f"Answer: {answer}")


if __name__ == "__main__":
    main()
