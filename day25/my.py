#printing the pattern

#i = 7
for j in range(0,4):
    for i in range(4, i-1):
        print("*",end="")
        i -= 1
    print("\n")