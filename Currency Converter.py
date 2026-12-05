print("Currency Converter")
print("1. INR to USD")
print("2. USD to INR")
print("3. INR to EUR")
print("4. EUR to INR")

choice = int(input("Enter Your Choice: "))

if choice == 1:
    inr = float(input("Enter INR: "))
    print("USD =", inr * 0.01176)

elif choice == 2:
    usd = float(input("Enter USD: "))
    print("INR =", usd * 85)

elif choice == 3:
    inr = float(input("Enter INR: "))
    print("EUR =", inr * 0.0102)

elif choice == 4:
    eur = float(input("Enter EUR: "))
    print("INR =", eur * 98)

else:
    print("Invalid Choice!")
