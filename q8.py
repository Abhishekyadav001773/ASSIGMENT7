# Write a python script to check whether a given year is a leap year or not.

Leap_year=int (input("Enter the year-:"))

if Leap_year%400==0 and Leap_year%100==0 or Leap_year%4==0:
    print (f"Leap year")
else:
    print ("Not leap year")