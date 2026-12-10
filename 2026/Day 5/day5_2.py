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
    buttons = file.readline().strip()
available_buttons = re.findall(r"\[([^\]]+)\]", buttons)
all_zwischensummen = []
summe = 0

def apply_btn(zwischensumme, option):
    match option:
        case str(s) if s.startswith("/"):
            return int(divide(str(zwischensumme), s[1:]))
        case str(s) if s.startswith("*"):
            return int(multiply(str(zwischensumme), s[1:]))
        case "oct":
            return int(to_octal(str(zwischensumme)))
        case "bksp":
            return int(bksp(str(zwischensumme)))
        case str(s) if "->" in s:
            x, y = s.split("->", 1)
            return int(replaceNum(str(zwischensumme), x, y))
        case str(s) if s.isdigit():
            return int(append(str(zwischensumme), s))
        case _:
            raise ValueError(f"Unbekannte Option: {option}")


def press_btn(current_val, option, limit=4):
    new_val = apply_btn(current_val, option)
    if len(str(abs(new_val))) > limit:
        return current_val
    return new_val


def find_reachable_vals(options, limit=4):
    visited = {0}
    pending = [0]
    while pending:
        current = pending.pop()
        for option in options:
            new = press_btn(current, option, limit)
            if new not in visited:
                visited.add(new)
                pending.append(new)
    return visited


reachable_vals = find_reachable_vals(available_buttons)

print("Number of distinct vals:", len(reachable_vals))
print("Sum:", sum(reachable_vals))