data = "java script is a"
x = data.index("a") #exception if char is not found..
print(x)

x = data.find("z") #-1 if char is not found..
print(x)

x = data.index("a",4) #starts find index from 2nd index
print(x)

x = data.index("i",4,10) #starts find index from 2nd index
print(x)