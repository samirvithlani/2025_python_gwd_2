name = "royal"
print(name)

print(name[0])
#name[0] = "R" #TypeError: 'str' object does not support item assignment

# r o y a l
# 0 1 2 3 4
# -5-4-3-2-1

print(name[-1])

l =len(name)
print("len of name = ",l)

#loop
# for i in range(0,l):
#     print(name[i])

# for i in range(0,len(name)):
#     print(name[i])

# for i in range(len(name)):
#     print(i,name[i])

#for each loop:
for i in name:
    print(i) #elements
    
    