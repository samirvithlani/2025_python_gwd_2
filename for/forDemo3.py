#take sp :
#take ep:

#if sp is less then ep --> eg sp  1 ep =5 --> 1 ,23,4,5
#if sp is gt then ep ---> eg sp 8 ep - 2 -->8,7,6,5,4,3,2
#only 1 for loop

sp = int(input("enter sp :"))
ep = int(input("enter ep :"))

step = None
if sp<ep:
    step = 1
    ep+=1
else:
    step = -1
    ep-=1


for i in range(sp,ep,step):
    print(i,end=" ")        