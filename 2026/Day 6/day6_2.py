with open("day6_input.txt", "r") as file:
    lines = file.readlines()

connections = {}
for line in lines:
    point, conn = line.replace("\n", "").split("-")
    if not connections.get(point):
        connections[point] = conn.split(",")
    else:
        connections.update({f"{point}": connections.get(point) + conn.split(",")})
    for i in list(conn.split(",")):
        connections.update({f"{i}": [point] if connections.get(i) == None else connections.get(i) + [point]})


def find_corner(lights: dict):
    for key, value in lights.items():
        if len(value) == 2:
            return key
    return None


def build_first_row(lights: dict, corner: str):
    row = [corner]
    current = corner
    while True:
        nextLight = None
        for light in lights[current]:
            if len(lights[light]) <= 3 and light not in row:
                nextLight = light
                break
        if nextLight == None:
            break
        row.append(nextLight)
        current = nextLight
        if len(lights[current]) == 2:
            break
    return row


def build_grid(lights: dict):
    corner = find_corner(lights)
    # print("Corner:", corner)
    grid = [build_first_row(lights, corner)]
    placed = list(grid[0])

    while len(placed) < len(lights):
        new_row = []
        for light in grid[-1]:
            below = [l for l in lights[light] if l not in placed]
            new_row.append(below[0])
        placed = placed + new_row
        grid.append(new_row)
    return grid


def print_grid(grid: list):
    farben = {"1": "\033[41m", "2": "\033[42m", "3": "\033[44m"}
    for row in grid:
        line = ""
        for light in row:
            if farben.get(light):
                line = line + f"{farben.get(light)}{light:>2}\033[0m"
            else:
                line = line + " ·"
        print(line)


grid = build_grid(connections)
print_grid(grid)

positions = {}
for y in range(len(grid)):
    for x in range(len(grid[y])):
        positions.update({f"{grid[y][x]}": (x, y)})

print("1:", positions["1"], "2:", positions["2"], "3:", positions["3"])

known = {"1": (47.0, 30.0), "2": (29.0, 59.0), "3": (56.0, 35.0)}

def get_transformation(positions: dict, known: dict):
    gx1, gy1 = positions["2"][0] - positions["1"][0], positions["2"][1] - positions["1"][1]
    gx2, gy2 = positions["3"][0] - positions["1"][0], positions["3"][1] - positions["1"][1]
    ex1, ey1 = known["2"][0] - known["1"][0], known["2"][1] - known["1"][1]
    ex2, ey2 = known["3"][0] - known["1"][0], known["3"][1] - known["1"][1]
    det = gx1 * gy2 - gx2 * gy1
    if det == 0:
        return None

    a = (ex1 * gy2 - ex2 * gy1) / det
    b = (ex2 * gx1 - ex1 * gx2) / det
    c = (ey1 * gy2 - ey2 * gy1) / det
    d = (ey2 * gx1 - ey1 * gx2) / det

    tx = known["1"][0] - (a * positions["1"][0] + b * positions["1"][1])
    ty = known["1"][1] - (c * positions["1"][0] + d * positions["1"][1])
    return a, b, c, d, tx, ty


def get_real_pos(light: str):
    if positions.get(light) == None:
        print("Gibt es nicht:", light)
        return None
    x, y = positions[light]
    return (a * x + b * y + tx, c * x + d * y + ty)

a, b, c, d, tx, ty = get_transformation(positions, known)
for light in ["2026"]:
    print(light, get_real_pos(light))