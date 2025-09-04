# Write a python script to accept one complex number from the user and display the
# greater number between real part and imaginary part

User_input=input("Enter the complex number (e.g 2+5j):-")

Complex_number=complex(User_input)

real_part=Complex_number.real
imag_part=Complex_number.imag

print (f"real part:{real_part}")
print (f"Imaginary part:{imag_part}")

if real_part>imag_part:
    print("Greater then imag part")
elif imag_part>real_part:
    print ("Greater then real part")
else:
    print ("Both part are qual")