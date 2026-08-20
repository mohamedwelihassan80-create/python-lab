from utils import square, is_even, celcius_to_fahrenheit, greet

name = input("Enter your name: ")

number = float(input("Enter a number: "))

print(greet(name))
print("Square:", square(number))

if is_even(number):
    print("The number is even.")
else:
    print("The number is odd.")

print("Fahrenheit:", celcius_to_fahrenheit(number))
