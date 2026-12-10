import re

def append(num:str, append: str):
    if num != "0":
        return f"{num}{append}"
    else:
        return append

def multiply(num: str, toMultiply: str):
    return str(int(num) * int(toMultiply))

def divide(num: str, toDivide: str):
    return str(int(num)//int(toDivide))

def replaceNum(num: str, a: str, b: str):
    return num.replace(a,b)

def to_octal(num: str):
    return str(oct(int(num))[2:])

def bksp(num: str):
    if len(num) > 1:
        return num[:-1]
    else:
        return "0"

with open("day5_input.txt", "r") as file:
    buttons = file.readline()
    summe = 0
    zwischensummen = []
    print(buttons)
    available_buttons = re.split(r"\[([^\]]+)\]", buttons)
    available_buttons = [x for x in available_buttons if x.strip()]
    print(available_buttons)
    for a in available_buttons:
        for b in available_buttons:
            for c in available_buttons:
                print(a,b,c)
                zwischensumme = "0"
                for i in [a,b,c]:
                    match i:
                        case str(s) if s.startswith("/"):
                            toDivide = s.replace("/","")
                            zwischensumme = int(divide(str(zwischensumme),toDivide))
                        case str(s) if s.startswith("*"):
                            toMultiply = s.replace("*", "")
                            zwischensumme = int(multiply(str(zwischensumme), toMultiply))
                        case "oct":
                            zwischensumme = int(to_octal(str(zwischensumme)))
                        case "bksp":
                            zwischensumme = int(bksp(str(zwischensumme)))
                        case str(s) if re.match(r"(.*->.*)", s):
                            x,y = s.split("->")
                            zwischensumme = int(replaceNum(str(zwischensumme),x,y))
                        case str(s) if re.match(r"(\d*)", s):
                            zwischensumme = int(append(str(zwischensumme), str(s)))
                        case _:
                            print("huh?")
                zwischensummen.append(zwischensumme)
    clean_zwischensummen = list(set(zwischensummen))
    for c in clean_zwischensummen:
        summe += int(c)
    print("summe:",summe)