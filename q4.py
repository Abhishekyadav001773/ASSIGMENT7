# Write a python script to print greater between two numbers. Print number only once
# even if the numbers are the same.

Number1=int (input("Enter a number"))
Number2=int (input("Enter a number"))

if (Number1>Number2):
    print (f"The greater number1-:{Number1}")
elif(Number2>Number1):
    print (f"The grater number2-:{Number2}")

elif Number1==Number2:
    print (f"Both value are equal")
else:
    print("both are not equal")