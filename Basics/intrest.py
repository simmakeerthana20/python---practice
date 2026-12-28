#calculating simple and compound intrest
p,n,r=eval(input("enter the values of principle amount,time and rate values:"))
si=p*n*r/100
#compound intrest= amount-p
x=1+r/100
amount=p*(x**n)
ci=amount-p
print("simple intrest is",format(si,'.2f'))
print("compound intrest is",format(ci,'.2f'))
