print("Enter the base of you input number: ")
print("1. Binary")
print("2. Octal")
print("3. Decimal")
print("4. Hexadecimal")

choice = input("Enter your choice (1-4): ")

num = input("Enter the number to convert: ")

if choice == "1":
    decimal_value = int(num,2)
elif choice == "2":
    decimal_value = int(num,8)
elif choice == "3":
    decimal_value = int(num)
elif choice == "4":
    decimal_value = int(num,16)
else:
    print("Invalid choice. Please choose from 1 to 4")
    exit()

print("\nConcersion Results: ")
print("Binary: ", bin(decimal_value)[2:])
print("Octal: ", oct(decimal_value)[2:])
print("Decimal: ", decimal_value)
print("Hexadecimal: ", hex(decimal_value)[2:].upper())

