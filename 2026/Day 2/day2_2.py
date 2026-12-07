with open("day2_input.txt", "r") as file:
    input = file.read()

def check_distance(start, end):
    pattern = ["r", "o", "y", "g", "b", "v"]
    distance = 0
    start = pattern.index(start)
    if start == pattern.index(end):
        return 6
    while start != pattern.index(end):
                if start >= 5:
                    start = -1
                start += 1
                
                distance += 1
    return distance

counts = {}
startpoint = "r"
for waypoint in input:
    if counts.get(waypoint):
        counts.update({f"{waypoint}": (int(counts.get(waypoint)) + 1)})
    else:
        counts[waypoint] = 1

steps = 0
new_order = []

for i in range(len(input)):
    next_point = ""
    dist_to_next = 0
    for point in counts:
        dist = check_distance(startpoint, point)
        if dist > dist_to_next:
            next_point = point
            dist_to_next = dist
    new_order.append(next_point)
    counts[next_point] = counts[next_point] -1
    if counts[next_point] <= 0:
        counts.pop(next_point)
    
new_order_string = ""
for t in new_order:
    new_order_string = new_order_string + t
print(new_order_string)