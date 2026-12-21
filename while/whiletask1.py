f=0
m=0
l=0

while f<=9:
    print(f"{f}:{m}:{l}")
    
    l = l + 1
    if l==10:
        l=0
        m = m+1
    if m==10:
        m=0
        f = f+1

print("display done..")            
    