#1
print("Hello, World!")

#2
print("The sum of", 2,"and", 3,"is", 2+3)

#3
name = "Alice"
age = 25
print(f"My name is {name} and I am {age} years old.")

#4
name = "Bob"
age = 30
print("My name is {}, and i am {} years old.".formart(name, age))

#5
print("Hello," + "World!")

#6
print("First line\nSecond line")
print("Tabbed/ttext")
print("Double quote:\" and Single quote:\'")

#7
x = 42
print("The value of x is:", x)

#8
print("", "is", "fun", sep="-")

#9
print("This is line one.", end="")
print("This is line two.")

#10
print("This is the first part", end="")
print(",and this is the second part.")

#11
with open("output.txt","w") as f:
  print("This is written to a file.",file=f)

#12
print("Unicode example: \u2713 \u2605")

#13
print(r"This is a raw string: \n won't be interpreted as a newline.")

#14
my_list = [1,2,3]
my_dict = {"a":1,"b",2}
print("List:", my_list)
print("Dictionary:", my_dict)

#15
for i in range(5):
  print(f"Number: {i}")

#16
x = 10
y = 20
print(f"Debug: x={x}, y={y}, sum={x+y}")
