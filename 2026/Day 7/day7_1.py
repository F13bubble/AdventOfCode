with open ("test_input.txt", "r") as file:
    lines = file.readlines()

locations = []
instructions = {}
shovel = None
class Location:
    def __init__(self, id, x=None, y=None):
        self.id = id
        self.cordX = x
        self.cordY = y

def has_cords(id):
    for p in locations:
        print("Compairing", id, p.id)
        if p.id == id:
            print("LOCATION FOUND")
            return p
    return None

def is_between(id, a, b):
    aX = None
    aY = None
    loca = has_cords(a)
    if loca:
        aX = loca.cordX
        aY = loca.cordY
        print(f"Loc {a} has cords", aX, aY)
    else:
        print("no location found:", a)
    locb = has_cords(b)
    if locb:
        bX = locb.cordX
        bY = locb.cordY
        print(f"Loc {b} has cords", bX, bY)
    else:
        print("no location found:", b)
        get_cords(instructions.get(b))

def is_from(id, target, x,y):
    loc_target = has_cords(target)
    if loc_target:
        print("found location:", id, int(loc_target.cordX)+int(x), int(loc_target.cordY)+int(y))
        locations.append(Location(id, int(loc_target.cordX)+int(x), int(loc_target.cordY)+int(y)))
    else:
        print(target, "has no location")
        get_cords(instructions.get(target))


def get_cords(inst):
    inst = str(inst).replace("[", "").replace("]", "").replace("\'", "")
    id = inst.split()[0]
    print("Getting", inst)
    if "is at" in inst:
        inst = inst.replace("is at","").replace("[", "").replace("]", "").replace("\'", "").split()
        x,y = inst[-1].split(",")
        print(x,y)
        locations.append(Location(inst[0], x,y))
        print(Location(inst[0], x,y))
        return Location(inst[0], x,y)
    if "is between" in inst:
        inst = inst.replace("is between","").replace(id, "").replace("and","").replace("[", "").replace("]", "").replace("\'", "").strip().split()
        is_between(id, inst[0], inst[1])
        # print(inst,"now getting a", inst[0])
        # a = get_cords(instructions.get(inst[0]))
        # print("a",a.id,a.cordX,a.cordY)
        # b = get_cords(instructions.get(inst[1]))
        
        # print("B",b)

    if "from" in inst:
        print("from", inst)
        inst = inst.replace("is","").replace("from","").replace("[", "").replace("]", "").replace("\'", "").strip().split()
        print(inst)
        is_from(inst[0], inst[-1], inst[1].split(",")[0], inst[1].split(",")[1])


for inst in lines:
    id = inst.split()[0]
    inst = inst.replace("\n","")
    instructions.update({f"{id}": [inst] if instructions.get(id) == None else instructions.get(id) + [inst]})
    if id == "SHOVEL":
        shovel = inst

    if "is at" in inst:
        inst = inst.replace("is at","").split()
        x,y = inst[-1].split(",")
        print(x,y)
        locations.append(Location(inst[0], x,y))
        print(Location(inst[0], x,y))

print(instructions)
print(shovel)

get_cords(shovel)

for i in locations:
    print(i.id, i.cordX, i.cordY)
