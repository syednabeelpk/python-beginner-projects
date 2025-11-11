no1=eval(input("Enter your first number:"))
no2=eval(input("Enter your second number:"))
op=str(input("Enter the operation (+, -, *, /, %, //, **):"))
if op=='+':
    result=no1+no2
    print(f"{no1} + {no2} is",result)
elif op=='-':
    result=no1-no2
    print(f"{no1} - {no2} is",result)
elif op=='*':
    result=no1*no2
    print(f"{no1} * {no2} is",result)
elif op=='/':
    result=no1/no2
    print(f"{no1} / {no2} is",result)
elif op=='%':
    result=no1%no2
    print(f"{no1} % {no2} is",result)
elif op=='//':
    result=no1//no2
    print(f"{no1} // {no2} is",result)
elif op=='**':
    result=no1**no2
    print(f"{no1} ** {no2} is",result)
else:
    print("Invalid operation. Please enter one of +, -, *, /.")