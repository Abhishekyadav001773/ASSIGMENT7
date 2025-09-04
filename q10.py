# Write a python script to take the month value in numeric format and display the
# number of days in it.

month = int(input("Enter month number (1-12): "))
year = int(input("Enter year: "))

if month<1 or month>12:
    print ("Enter the right value (1,12):-")
elif month==2:
    # check the leap year
    if (year%4==0 and year%100 !=0)or(year%400==0):
        print ("February has 29 days (leap Year)")
    else:
        print ("February has 28 day")
elif month==2  or month==4 or month==6 or month==11:
    print ("This month has 30 day")
else:
    print ("This month has 31 day")