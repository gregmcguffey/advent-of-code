# input = "input.txt"
input = "sample-p1.txt"


def readInput(filePath):
    with open(filePath, "r") as file:
        return [line.strip() for line in file.readlines()]


def main():
    print(f"Reading input from: {input}")
    instructions = readInput(input)

    # All the lights are not in list as main light. In sample light 2 & 4 are missing.
    # Walk through and create complete diagram. Will end up with dictionary with light
    # as a key and value is array of connected lights.
    diagram = {}
    for instruction in instructions:
        light, conns = instruction.split("-")[0], instruction.split("-")[1].split(",")
        connections = diagram[light] if light in diagram else set()
        connections.update(conns)
        diagram[light] = connections

    # Now expand diagram by walking each light's connections
    for main_light, connections in list(diagram.items()):
        for connected_light in connections:
            curr_conn = (
                diagram[connected_light] if connected_light in diagram else set()
            )
            curr_conn.add(main_light)
            diagram[connected_light] = curr_conn

    print("Full diagram")
    for light, all_conns in sorted(diagram.items()):
        print(f"{light} -> {sorted(all_conns)}")

    # build the grid, find the corners first, they will have two connections
    corners = {k: v for k, v in diagram.items() if len(v) == 2}
    print(f"corners")
    for l, c in corners.items():
        print(f"  {l} -> {c}")

    # edges will have three connections. need to make directional diagram at this point
    # It's a square, so doesn't really matter which corner is top right. So start with
    # a corner and find one of the edges and walk to next corner...but the edges have three
    # connections, so we want the other connection that is an edge. So, lets get a dictionary
    # of edges to pick from
    edges = {k: v for k, v in diagram.items() if len(v) == 3}
    print(f"edges")
    for l, e in edges.items():
        print(f"  {l} -> {e}")

    top_left = next(iter(corners))
    print(corners.keys())
    print(f"top left: {top_left}")


if __name__ == "__main__":
    main()
