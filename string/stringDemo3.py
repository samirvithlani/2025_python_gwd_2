data = "java"
#if a is present or not if yes give index if not return None
index = None
for i in range(len(data)):
    if "a" == data[i]:
        index = i
        break

print(index)    

    