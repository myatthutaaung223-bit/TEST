#input two numbers 
num1 = int(input("Enter first num : "))
num2 = int(input("Enter second num : "))
# input user's calculation
calculation = input("Enter your calculation (+,-,*,/) : ")

#using if function
if calculation == "+":
    print( num1,"+",num2,"=",num1+num2)

if calculation == "-":
    print( num1,"-",num2,"=",num1-num2)

if calculation == "*":
    print( num1,"*",num2,"=",num1*num2)

if calculation == "/":
    print( num1,"/",num2,"=",num1/num2)

#Error handling
if calculation not in ["+","-","*","/"]:
    print("Calculation input error!!!")
    