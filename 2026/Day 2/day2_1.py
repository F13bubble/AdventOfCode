pattern = ["r", "o", "y", "g", "b", "v"]

startpoint = "r"
steps = 0
with open("day2_input.txt", "r") as file:
    input = file.read()
    print(input)
    for waypoint in input:
        currentpos = pattern.index(startpoint)
        if currentpos == pattern.index(waypoint):
            steps += 6
        while currentpos != pattern.index(waypoint):
            print(currentpos, steps)
            if currentpos >= 5:
                currentpos = -1
            currentpos += 1
            
            steps += 1
        startpoint = pattern[currentpos]
        print(waypoint)

print(steps)
