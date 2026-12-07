age = int(input("enter Age : "))
eligibleAge=None

if age>=18:
    print("eliegible for DL:")
    if age>21:
        print("eligible for mrrige")
    else:
        print("not eligible for marrige:")    
else:
    print("not eligible for DL:")    
    eligibleAge = 18-age
    print(f"eligible after {eligibleAge} Years",)        
    if age>=16:
        print("eligible for Lerning DL:")
    else:
        print("use cycle..")    

