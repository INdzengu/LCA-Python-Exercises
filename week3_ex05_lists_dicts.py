#Question 1 
fruits = ['apple', 'banana', 'cherry', 'date', 'elderberry']
fruits.append(input("Enter a fruit to add at the end of the list: "))
fruits.insert(0, input("Enter a fruit to add at the beginning of the list: "))
fruit_to_remove = input("Enter fruit to remove: ")
fruits.remove(fruit_to_remove)
print(fruits)

#Question 2
numbers = [1, 2, 3, 4, 5]
total_sum = 0           
numbers_squared = []

for num in numbers:
    total_sum += num    
    result = num ** 2
    numbers_squared.append(result)

print(numbers_squared)
result_avg = total_sum / len(numbers)
print("Sum:", total_sum)              
print("Average:", result_avg)

#Question 3
countries_capitals = {
    "France": "Paris",
    "Spain": "Madrid",
    "Italy": "Rome",
    "Germany": "Berlin",
    "Portugal": "Lisbon"
}

countries_capitals.update({"Belgium": "Brussels"})
countries_capitals.update({"Spain": "Barcelona"})
countries_capitals.pop("Italy")
print(countries_capitals)

#Question 4
fruit_colors = {
    "apple": "red",
    "banana": "yellow",
    "cherry": "red",
    "date": "brown",
    "elderberry": "purple"
}
keys=fruit_colors.keys()
print(keys)
values=fruit_colors.values()
print(values)

for keys, values in fruit_colors.items():
  print(keys, "is", values)   

fruitname=input("Enter a fruit name to check its color: ")
if fruit_colors.get(fruitname):
  print("The color of", fruitname, "is", fruit_colors[fruitname])
  