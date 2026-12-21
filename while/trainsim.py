trainA=0
trainB=300

speedA=60
speedB=40

time=0

while trainA<trainB:
    #trainA = 0 + 1 =1
    #180
    trainA = trainA + speedA/60
    #trainB = 300-0.66
    #120
    trainB = trainB-speedB/60
    
    time+=1 #1
    
    print(f"after {time} minute")
    print(f"Train A pos {trainA} kM")
    print(f"Train B pos {trainB} kM")
    
    if trainA>=trainB:
        print("both train met:")
        break
    
print("Total time to meet",time)    
print("Meeitng position",trainA)
    