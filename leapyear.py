year=eval(input("enter any number:"))
if (year%4==0 and year%100!=0) or year%400==0 :
    print("given year is a leapyear")
else:
    print("given year is not aleap year")
