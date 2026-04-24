
fruits = ["apple", "banana", "cherry", "date", "elderberry"]
for fruit in fruits:
  print(fruit)

count = 5
while count >= 1:
    print(count)
    count -= 1

for x in range(1, 11):
    result = x ** 2
    print(f"The square of {x} is {result}")
  
import random
colours = ["red", "green", "blue", "yellow", "purple"]
for x in range(0,3):
  print(random.choice(colours))
import math_operations 
result = 0 
count = 0

while count <= 5:
    # We use the module name 'math_operations' to call the functions
    result = math_operations.add(result, 3)
    result = math_operations.subtract(result, 1)
    result = math_operations.multiply(result, 4)
    result = math_operations.divide(result, 2)
    
    print(f"Loop {count}: The current result is {result}")
    count += 1