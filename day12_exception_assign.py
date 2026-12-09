'''
# example 1
def try_except_func_1(divide_by):
    try : 
        return 10 / divide_by
    except ZeroDivisionError:
        print("Inside ZeroDivisionError except block")
        return 0
    except FileNotFoundError:
        # logic to handle error of file not found
        print("Inside FileNotFoundError except block")
        return 0
    except Exception as e:
        print("Inside Base Exception except block")
        return e
'''
'''
Exception catches many common errors,
 including TypeError. 
 The as e part gives you access to the actual error object 
 inside that block. In your code, return e hands 
 that object back to whoever called the function.
'''
# Example  2
def try_except_func_2(divide_by):
    try : 
        return 10 / divide_by
    except Exception as e:
        print("Inside Base Exception except block")
        return e

# to test the program run this functions  for exammple 2
result = try_except_func_2(2)  # change the value to "2" 

print(type(result).__name__)
print(result)

'''
to test the program run this functions for Example 1
value_to_pass = "hello" # you can add 2 or 0 to find the exception .
value_1 = try_except_func_1(value_to_pass)
print(value_1)
print(type(value_1))
'''