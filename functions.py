#1 basic function definition
def test():
    print("Hello, World!")
test() #call the function


#2 function with parameters
def test(name):
    print(f"Hello, {name}!")
test("John")


#3 function with return value
def add(a, b):
    return a + b

result = add(3, 5)
print(result)


#4 default parameter values
def greet(name="Guest"):
    print(f"Hello, {name}!")

greet()
greet("Alice")


#5 keyword arguments
def describe_person(name, age):
    print(f"{name} is {age} years old.")

describe_person(age=25, name="Alice")


#6 variable-length arguments (*args)
def add_all(*args):
    return sum(args)

print(add_all(1,2,3,4))


#7 variable-length keyword arguments (**kwargs)
def print_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_details(name="Alice", age2=25, city="New York")


#10 functions with conditional logic
def check_number(num):
    if num > 0:
        return "Positive"
    elif num < 0:
        return "Negative"
    else:
        return "Zero"
print(check_number(-5))


#11 functions reutnring multiple values
def calculate(a, b):
    return a+b, a-b, a*b, a/b

result = calculate(10,2)
print(result)


#12 recursive functions
def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n-1)

print(factorial(5))


#14 functions with pass/placeholder
def do_nothing():
    pass


#15 function as a first-class object
def greet(name):
    return f"Hello, {name}!"

say_hello = greet
print(say_hello("Alice"))

#passing a function
def execute(func, name):
    return func(name)

print(execute(greet, "Bob"))


#16 higher-order functions
def apply_function(func, value):
    return func(value)
print(apply_function(lambda x: x ** 2,3))


#17 generator functions
def generate_numbers():
    for i in range(5):
        yield i
    for num in generate_numbers():
        print(num)


#21 functions with error handling
def divide(a,b):
    try:
        return a/b
    except ZeroDivisionError:
        return "Cannot be divided by zero."

print(divide(10,2))
print(divide(10,0))


#22 function with global variables
count = 0
def increment():
    global count
    count += 1
increment()
print(count)