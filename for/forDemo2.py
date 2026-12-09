# 0 1 1 2 3 5 8 15
a = 0
b = 1

print(f"{a} {b}",end=" ")

for i in range(1,10):
    # 0 + 1 = 1
    # 1 + 1 = 2
    # 1 + 2 = 3
    sum = a + b
    print(sum,end=" ") #1 2
    #a =1
    #a =1
    a = b
    #b = 1
    #b = 2
    b = sum
    