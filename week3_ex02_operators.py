# Exercise 02: Operators and Conditional Logic
#Question 1
x= int(input("Enter a number for x: "))
y= int(input("Enter a number for y: "))
x += 3
y *= 2
result = x / y
print("The result is : " + str(result))
#Question 2
a = int(input("Enter a number for a: "))
b = int(input("Enter a number for b: "))  
c = int(input("Enter a number for c: "))
if (a>b) or (b%2==0 and c<=a):
  final_condition = True
else:
  final_condition = False
print(f"final_condition: {final_condition}")

#Question 3: Conditional Statements
score=int(input("Enter a test score (0-100): "))
if score>0 and score<=100:
  if score>=90 and score<=100:
    grade = 'A'
  elif score>=80 and score<=89: 
    grade = 'B'   
  elif score>=70 and score<=79:
    grade = 'C' 
  elif score>=60 and score<=69:
    grade = 'D'
  else:    grade = 'F'
  print(f"Your grade is: {grade}")  
else:  print("Invalid score. Please enter a number between 0 and 100.")

#Question 4: Simple Calculator
num1=float(input("Enter the first number: "))
num2=float(input("Enter the second number: "))
operator=input("Enter an operator (+, -, *, /): ")
if operator == '+':
  result = (num1) + (num2)
elif operator == '-':
  result = (num1) - (num2)
elif operator == '*':
  result = (num1) * (num2)
elif operator == '/' and num2 != 0:
  result = (num1) / (num2)
else: print("Error: Division by zero is not allowed.")
if num1>0 and num2>0:
  print(f"The result of {num1} {operator} {num2} is: {result}")
  