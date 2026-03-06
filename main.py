num = int(input("\nEnter a number: "))

odd_numbers = [i for i in range(num) if i % 2 != 0]

even_numbers = [i for i in range(num) if i % 2 == 0]

print("\nOdd numbers:", odd_numbers)
print("Even numbers:", even_numbers)


fruits = [str(input("\n\n\nEnter 1st fruit name in lowercase letters: ")), str(input("Enter 2nd fruit name in lowercase letters: ")), str(input("Enter 3rd fruit name in lowercase letters: ")), str(input("Enter 4th fruit name in lowercase letters: ")), str(input("Enter 5th fruit name in lowercase letters: "))]

cap_fruits = [i.capitalize() for i in fruits]

print("\nOriginal fruit list: ", fruits)
print("Capitalized fruit list: ", cap_fruits)