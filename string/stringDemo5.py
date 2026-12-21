fname = "virat"
lname = "kohli"

fullname = fname+" "+lname
print(fullname)

data1 = "hi"
data2 = data1
print(data2)
revdata =""
#reverse loop

for i in range(len(data1)-1,-1,-1):
    #print(data1[i])
    revdata+=data1[i]

print(revdata)    

