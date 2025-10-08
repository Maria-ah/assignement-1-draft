# Function 1: Using Python built-in functions
# This function should take three numbers as input and return their max.
def built_in_functions_max(num1, num2, num3):
    # TODO: Implement this function
    list_of_numbers = [num1, num2, num3]
    return max(list_of_numbers)
#Calling function 1
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))
print("The maximum number is:", built_in_functions_max(num1, num2, num3))

# Function 2: Using Python built-in functions
# This function should take three numbers as input and return their min.
def built_in_functions_min(num1, num2, num3):
    # TODO: Implement this function
    list_of_numbers = [num1, num2, num3]
    return min(list_of_numbers)
    #Calling function 2
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))
print("The minimum number is:", built_in_functions_min(num1, num2, num3))

# Function 3: Conditional Statements – The If Statement
# This function should check if a number is positive, negative, or zero and return the corresponding message.
def check_number(number):
    # TODO: Implement this function
    if number > 0:
        return "positive"
    elif number < 0:
        return "negative"
    else:
        return "zero"
    #Calling function 3
number = float(input("Enter a number: "))
print("The number is:", check_number(number))

# Function 4: For Loop – Making a Star Shape
# This function should return a string representing a star shape.
def star_shape(rows):
    # TODO: Implement this function
    star_pattern = ""
    for i in range(1, rows + 1):
        star_pattern += "*" * i + "\n"
    return star_pattern
    #Calling function 4
rows = int(input("Enter number of rows for star shape: "))
print(star_shape(rows))

# Function 5: While Loop – Counting Multiples of 3
# This function should return a list of numbers from 1 to limit, replacing multiples of 3 with "Multiple of 3".
def count_multiples_of_3(limit):
    # TODO: Implement this function
    count = 1
    while count <= limit:
        if count % 3 == 0:
            print("Multiple of 3")
        else:
            print(count)
        count += 1
    #Calling function 5
limit = int(input("Enter the limit: "))
count_multiples_of_3(limit)

# Function 6: Sum of Even Numbers in a Range
# This function should calculate and return the sum of even numbers within a given range.
def sum_of_even_numbers(start, end):
    # TODO: Implement this function
    total = 0
    for num in range(start, end + 1):
        if num % 2 == 0:
            total += num
    return total
    #Calling function 6
start = int(input("Enter the start of the range: "))
end = int(input("Enter the end of the range: "))
print("The sum of even numbers is:", sum_of_even_numbers(start, end))