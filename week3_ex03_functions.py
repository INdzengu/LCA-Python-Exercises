#Question 1: Basic Function Definition and Calling  
def greet():
  print(f"Hello, World !")
greet()

#Question 2: Function with Parameters
def personalized_greeting(name):
  print(f"Hello, {name} !")
personalized_greeting("Iviwe")

# Question 3: Function with Return Value
def square(number):
  return number * number
print(f"The square of 5 is: {square(5)}")

# Question 4: Function with Multiple Parameters and Return Value
def rectangle_area(length, width):
  return length*width
print(f"The area of the rectangle is: {rectangle_area(4,5)}")

#Question 5: Using a Function as an Argument
def apply_operation(func,OperationNumber):
  return func(OperationNumber)
def double(DoubleNumber):
  return DoubleNumber*2
print(f"{apply_operation(double, 7)}")
print(f"{apply_operation(double, 5)}")