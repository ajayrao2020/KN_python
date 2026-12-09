numbers = [1, 2, 3, 4, 5, 6]

even_numbers = filter(lambda number: number % 2 == 0, numbers)

print(list(even_numbers))

#filter functions with regular functions 
def is_even(number):
    return number % 2 == 0

print(list(filter(is_even, numbers)))  # [2, 4, 6]