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


def clear_outer_lights(lights: dict):
    outer_lights = []
    for key, value in lights.items():
        if len(value) < 4:
            outer_lights.append(key)
    for i in outer_lights:
        lights.pop(i)
        for k in lights:
            lights[k] = [value for value in lights[k] if value != i]
    return lights

while len(connections) > 1:
    connections = clear_outer_lights(connections)

print(connections)