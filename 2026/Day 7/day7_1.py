with open ("day7_input.txt", "r") as file:
    lines = file.readlines()

locations = []
instructions = {}
shovel = None
path = []
class Location:
    def __init__(self, id, x=None, y=None):
        self.id = id
        self.cordX = x
        self.cordY = y

def has_cords(id):
    for p in locations:
        # print("Compairing", id, p.id)
        if p.id == id:
            # print("LOCATION FOUND")
            return p
    return None

def is_between(id, a, b):
    loca = has_cords(a)
    if loca:
        aX = loca.cordX
        aY = loca.cordY
    else:
        path.append(a)
        get_cords(instructions.get(a))
    locb = has_cords(b)
    if locb:
        bX = locb.cordX
        bY = locb.cordY
    else:
        path.append(b)
        get_cords(instructions.get(b))
    if loca and locb:
        targetX = (int(loca.cordX) + int(locb.cordX)) // 2
        targetY = (int(loca.cordY) + int(locb.cordY)) // 2
        locations.append(Location(id, targetX, targetY))

def is_from(id, target, x,y):
    loc_target = has_cords(target)
    if loc_target:
        locations.append(Location(id, int(loc_target.cordX)+int(x), int(loc_target.cordY)+int(y)))
    else:
        path.append(target)
        get_cords(instructions.get(target))


def get_cords(inst):
    inst = str(inst).replace("[", "").replace("]", "").replace("\'", "")
    id = inst.split()[0]
    if "is at" in inst:
        inst = inst.replace("is at","").replace("[", "").replace("]", "").replace("\'", "").split()
        x,y = inst[-1].split(",")
        locations.append(Location(inst[0], x,y))
    if "is between" in inst:
        inst = inst.replace("and","").replace("[", "").replace("]", "").replace("\'", "").strip().split("is between")
        inst = inst[-1].strip().split()
        is_between(id, inst[0], inst[1])

    if "from" in inst:
        inst = inst.replace("is","").replace("from","").replace("[", "").replace("]", "").replace("\'", "").strip().split()
        is_from(inst[0], inst[-1], inst[1].split(",")[0], inst[1].split(",")[1])

    for p in path:
        if has_cords(p):
            path.remove(p)


for inst in lines:
    id = inst.split()[0]
    inst = inst.replace("\n","")
    instructions.update({f"{id}": [inst] if instructions.get(id) == None else instructions.get(id) + [inst]})
    if id == "SHOVEL":
        shovel = inst

    if "is at" in inst:
        inst = inst.replace("is at","").split()
        x,y = inst[-1].split(",")
        locations.append(Location(inst[0], x,y))

get_cords(shovel)

while len(path) > 0:
    for p in path:
        get_cords(instructions.get(p))

get_cords(shovel)

for i in locations:
    print(i.id, i.cordX, i.cordY)
# print("------------------------------\n",shovel.id, shovel.cordX, shovel.cordY)
