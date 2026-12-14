seed = "" # seed as str
password_start = 0 # startvalue as int
password_length = 0 # length as int

workseed = [seed[i:i+1] for i in range(0,len(seed), 1)]

for step in range(password_start + password_length):
    to_append = workseed[step:(step+step+1)]
    workseed = workseed + to_append[::-1]

print(workseed[(password_start-1):(password_start+password_length-1)])
print("Password:", "".join(workseed[(password_start-1):(password_start+password_length-1)]))


# print(workseed)