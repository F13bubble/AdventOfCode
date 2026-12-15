from math import isqrt

seed = ""
password_start = 0
password_length = 0

password_start += 100000000000000

def char_at(index):
    while index >= len(seed):
        step = (isqrt(1 + 8 * (index - len(seed))) - 1) // 2
        block_start = len(seed) + step * (step + 1) // 2
        offset = index - block_start
        index = 2 * step - offset
    return seed[index]

print("Password:", "".join(char_at(i) for i in range(password_start - 1, password_start + password_length - 1)))
