import math

# Number 1


def add_two_numbers(num1, num2):
    return num1 + num2


print(add_two_numbers(3, 5))

# Number 2


def area_of_circle(r):
    area = math.pi * r**2
    return area


print(area_of_circle(30))


# Number 3


def add_all_nums(*numbers):
    sum = 0
    for number in numbers:
        if not isinstance(number, (int, float)):
            print(f"{number} n'est pas un nombre")
            continue
        sum += number
    return sum


print(add_all_nums(13, 14, "Ama"))

# Number 4


def convert_celsius_to_fahrenheit(celsius_temp):
    fahrenheit_temp = (celsius_temp * (9 / 5)) + 32
    return fahrenheit_temp


print(convert_celsius_to_fahrenheit(37))


# Number 5
def check_season(month):
    month = month.strip().title()
    if month in ["December", "January", "February"]:
        return "Winter"
    elif month in ["March", "April", "May"]:
        return "Spring"
    elif month in ["June", "July", "August"]:
        return "Summer"
    elif month in ["September", "October", "November"]:
        return "Automn"


print(check_season("april"))

# Number 8


def print_list(lst):
    for item in lst:
        print(item, end=" ")


print(print_list(["er", 1, 5, 7, True]))

# Number 9


def reverse_list(lst):
    return lst[::-1]


print(reverse_list([1, 2, 3, 4, 5]))
print(reverse_list(["A", "B", "C"]))

# Number 9


def add_item(lst, item_to_add):
    lst.append(item_to_add)
    return lst


food_staff = ["Potato", "Tomate", "Mango", "Milk"]
print(add_item(food_staff, "Meat"))
numbers = [2, 3, 7, 9]
print(add_item(numbers, 5))

# Level 2 Exercises


# Number 1
def evens_and_odds(number):
    even = 0
    odd = 0
    while number >= 0:
        if number % 2 == 0:
            even += 1
        else:
            odd += 1
        number -= 1
    print(f"The number of odds are {odd}")
    print(f"The number of evens are {even}")


evens_and_odds(100)


# Number 2
def factorial(number):
    if not isinstance(number, int) or number < 0:
        return "We don't want negative number of something other than numbers"
    fact = 1
    for i in range(2, number + 1):
        fact *= i
    return fact


print(factorial(5))


# Number 2
def is_empty(obj):
    if obj:
        return "Not Empty"
    else:
        return "Empty"


print(is_empty([]))
