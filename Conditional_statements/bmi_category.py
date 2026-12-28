w=int(input("enter your weight:"))
f=int(input("enter your hight in feet: "))
h=f*0.3048
bmi=w/(h**2)
print("your BMI is",format(bmi,'.2f'))
print("category",end="")
if bmi<18.5:
    print("under weight")
elif 18.5<=bmi<25:
    print("normal weight")
else:
    print("over weight")
