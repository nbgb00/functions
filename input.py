#1
name = input("What is your name?")
print("Hello," + name + "!")

#2
age = int(input("How old are you?"))
print(f"You are {age} years old.")

#3
height = float(input("Enter your height in meters: "))
print(f"Your height is {height} meters.")

#4
name = input("Enter your name (or press Enter to skip): ") or "Guest"
print(f"Hello {name}!")

#5
x, y = map(int, input("Enter two numbers seperated by a space: ").split())
print(f"The sum of {x} and {y} is {x+y}")

#6
numbers = [int(x) for x in input("Enter numbers seperated by space: ").split()]
print(f"{numbers}")

#7
items = input("Enter items seperated by commas: ").split(',')
print(f"items:{items}")

#8
while True:
    value = input("Enter a positive number")
    if value.isdigit():
        print(f"You entered a valid number:{value}")
        break
    else:
        print("Invalid input. Try again.")

#9
from getpass import getpass
password = getpass("Enter your password")
print("Password recoieved")

#10
color = input("What is your favorite color?").lower()
if color == "blue":
    print("You like the sky!")
else:
    print(f"{color.capitalize()} is a nice color!")

#11
path = input(r"Enter the file path (raw string): ")
print(f"You entered: {path}")

#12
response = input("Do you agree? (yes/no): ").strip().lower()
if response in ['yes', 'y']:
    print("You agreed!")
else:
    print("You disagree")

#13
char = input("Enter a single character: ")[0] #Take only the first character
print(f"You entered: {char}")

#14
key = input("Enter a key: ")
value = input("Enter a value: ")
my_dict = {key:value}
print(f"Dictionary: {my_dict}")

#15
numbers = []
while True:
    num = input("Enter a number (or type 'done' to finish): ")
    if num.lower() == 'done':
        break
    numbers.append(int(num))
print(f"Numbers entered:{numbers}")

#16
date = input("Enter a date (YYYY-MM-DD): ")
print(f"You entered:{date}")

#17
filename = input("Enter a file name to open: ")
print(f"Opening file: {filename}")
