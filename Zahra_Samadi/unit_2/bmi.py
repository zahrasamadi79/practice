#alculate body mass index(bmi)
weight=float(input("what is your weight?(kg)"))
height=float(input("what is your height?(cm)"))
height_meter=height/100
print("height_meter=",height_meter)
bmi=weight/height_meter**2
print("bmi=",bmi)
