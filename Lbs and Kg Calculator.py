value = input("What do you want to convert your value into? (lbs or kg): ").lower()

if value == "lbs":
    kg = float(input("Enter a value in kg: "))
    pounds = kg * 2.205
    print(f"{kg} is {pounds:.6} pounds")

elif value == "kg":
    k = float(input("Enter a value in lbs: "))
    kilo = k / 2.205
    print(f"{k}is {kilo:.2} kilogram")

else:
    print("Invalid value! Please enter lbs or kg.")
