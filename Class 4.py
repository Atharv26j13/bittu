i = int(input("Enter a number: "))
n = True
for x in range(i):
    if i == 2**x:
        print(f"{i} is 2 to the power of {x}")
    n = False
if n == True:
    print(f"{i} is not a power of 2")