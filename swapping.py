#sawpping without using third variable
n1,n2=eval(input("enter any two numbers: "))
print("before swapping the variables","n1=",n1,"n2=",n2)
n1=n1+n2
n2=n1-n2
n1=n1-n2
print("after swapping the variables","n1=",n1,"n2=",n2)

#method only used in python
n1,n2=eval(input("enter any number: "))
print("before swapping the variables","n1=",n1,"n2=",n2)
n1,n2=n2,n1
print("after swapping the variables","n1=",n1,"n2=",n2)
