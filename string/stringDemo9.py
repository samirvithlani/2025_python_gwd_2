data = "hi i am from india, india is beautiful country"

x =data.split(" ")
print(x)

a = ",".join(x)
print(a)

#data = data.replace("india","Bharat")
data = data.replace("india","Bharat",1)
print(data)