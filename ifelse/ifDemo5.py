'''
AND ,OR NOT

cond1 and  cond2

T ----->T --->T
T ----->F---->F
F-------------F

cond1 or cond2
F ----->T ----->T
F------>F------>F
T---------------T

'''

totalmarks = 201
maths = 98
att = 90

if (totalmarks>=200 and att>=90)or maths==100:
    print("you will get schollership")
else:    
    print("you will not get schollership")


