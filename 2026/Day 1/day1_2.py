with open("day1_input.txt", "r") as file:
    lines = file.readlines()

    IDs = {}

    for line in lines:
        num = line.replace("\n", "").strip()
        if IDs.get(num):
            IDs.update({f"{num}": (int(IDs.get(num)) + 1)})
        else:
            IDs[num] = 1

    valueKeys = []
    for _ in range(3):
        minnum, minval = min(IDs.items(), key=lambda item: item[1])
        IDs.pop(minnum)
        valueKeys.append(minnum)

    print(valueKeys)
    print(int(valueKeys[0]) * int(valueKeys[1]) * int(valueKeys[2]))