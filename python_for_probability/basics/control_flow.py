# if
if 2 > 1: print("yes") # yes

# if / else
if 1 > 2: print("yes")
else: print("no")      # no

# if / elif / else
x = 2
if x == 1: print("one")
elif x == 2: print("two") # two
else: print("other")

# while loop
i = 0
while i < 2:
    print(i) # 0, 1
    i += 1

# for loop (range)
for i in range(2):
    print(i) # 0, 1

# for loop (collection)
for v in ["a", "b"]:
    print(v) # a, b


# break
for i in range(5):
    if i == 2: break
    print(i) # 0, 1
