# def is_even(number):
#     return number % 2 == 0

numbers = [1,56,234,87,4,76,24,69,90,135]
# EVEN NUMBERS 
# even_numbers = [num for num in numbers if is_even(num)]

# even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

odd_numbers = list(filter(lambda x: x % 2 == 1, numbers))

print(odd_numbers)    


# ODD NUMBERS


