print("Unit Converter")
print("1.Kilometers to Miles")
print("2.Miles to Kilometers")
print("3.Celsius to Fahrenheit")
print("4. Fahrenheit to Celsius")
print("5.Kilograms → Pounds")
print("6.Meters → Feet")
print("7.Feet → Meters")
print("8.Pounds to Kilograms")


choice=int(input("Enter Your Choice:"))
if choice==1:
    km=int(input("Enter Km:"))
    print("Miles=",km*0.621371)
    
elif choice==2:
    miles=int(input("Enter m:"))
    print("kilometer=",miles*1.60934)
    
elif choice==3:
    celsius = int(input("Enter Celsius: "))
    print("Fahrenheit =", (celsius * 9/5) + 32)

elif choice==4:
    fahrenheit = int(input("Enter Fahrenheit: "))
    print("Celsius =", (fahrenheit - 32) * 5/9)

elif choice==5:
    kg = int(input("Enter Kilograms: "))
    print("Pounds =", kg * 2.20462)

elif choice==6:
    meters = int(input("Enter Meters: "))
    print("Feet =", meters * 3.28084)

elif choice==7:
    feet = int(input("Enter Feet: "))
    print("Meters =", feet * 0.3048)

elif choice==8:
    pounds = int(input("Enter Pounds: "))
    print("Kilograms =", pounds * 0.453592)

else:
    print("Invalid Choice!")
