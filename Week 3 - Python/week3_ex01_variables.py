name = input("What is your name ? :")
age = int(input("How old are you ? :"))
if age < 0:
    print("Age must be a positive number.")
else:
  print("Hello " + name + " you are " + str(age) + " years old.")
length =int(input("What is the length of the rectangle ? :"))
width = int(input("What is the width of the rectangle ? :"))
if length < 0 or width < 0:
    print("Length and width must be positive numbers.") 
else:
  rectangle_area = length * width
print("The area of the rectangle is " + str(rectangle_area))


celsius = float(input("Enter temperature in Celsius: "));
if celsius <0.0:
        print("Enter temperature in Celsius above 0")
else:
      print(celsius)
fahrenheit = (celsius * 9/5) + 32
print("Temperature in Fahrenheit: " + str(round(fahrenheit,2)))

