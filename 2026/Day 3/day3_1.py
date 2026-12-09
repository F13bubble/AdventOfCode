with open("day3_input.txt", "r") as file:
    lines = file.readlines()
posX = 0
posY = 0

TreePos = {}
square_counter = 0

def check_line(lineIndex: int, lineTreeCount: int):
    square_counter = 0

    treffer = {
        key: value
        for key, value in TreePos.items()
        if value.endswith(f",{str(lineIndex)}")
    }
    # print(treffer)

    for k, v in treffer.items():
        for i in range(1,lineTreeCount,1):
            distance = int((list(treffer.values())[i]).split(",")[0]) - int(v.split(",")[0])
            if distance > 0:
                # print("Seach for:", f"{int(v.split(",")[0])},{(int(v.split(",")[1]) + distance)}", f"{int(v.split(",")[0]) + distance},{int(v.split(",")[1]) + distance}")
                if f"{int(v.split(",")[0])},{(int(v.split(",")[1]) + distance)}" in TreePos.values() \
                    and f"{int(v.split(",")[0]) + distance},{int(v.split(",")[1]) + distance}" in TreePos.values():
                    square_counter += 1

    return square_counter

def check_squares():
    counter = 0
    linecounts = {}
    for line in TreePos:
        lineNum = int(TreePos[line].split(",")[1])
        linecounts[lineNum] = linecounts.get(lineNum, 0) + 1

    for key, value in linecounts.items():
            counter += check_line(key, value)   
    print("----------------------------------")
    print("Found squares: ", counter)



        
lineIndex = 0
treeCount = 0
for line in lines:
    spotIndex = 0
    for spot in line:
        if spot == "#":
            TreePos.update({f"{treeCount}": f"{spotIndex},{lineIndex}"})
            treeCount +=1
        spotIndex += 1
    spotIndex = 0
    lineIndex += 1

check_squares()