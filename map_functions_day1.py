numbers = [1, 2, 3]

doubled = map(lambda number: number * 2, numbers)

print(list(doubled))


#map() also works with regular functions
values = ["10", "20", "30"]

numbers = list(map(int, values))

print(numbers)  # [10, 20, 30]