squares_list = [number ** 2 for number in range(1, 4)]
squares_generator = (number ** 2 for number in range(1, 4))

print(squares_list)             # [1, 4, 9]
print(next(squares_generator))  # 1
print(next(squares_generator))  # 4
