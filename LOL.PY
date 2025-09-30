import math

def calculate ():
    num = int(input("Enter first number:"))
    num2 = int(input("Enter second number:"))

    lcm_value = math.lcm(num,num2)
    print("The LCM of",num,"and",num2,"is",lcm_value)

calculate()