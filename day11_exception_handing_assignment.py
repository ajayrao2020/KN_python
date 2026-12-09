import os

def get_input_from_txt(file_name):
    filepath = os.path.join(os.getcwd(), file_name)
    f = open(filepath, 'r+')

    content = f.read().strip()
    number = float(content)
    return number

def main_code(file_name):
    data = get_input_from_txt(file_name)
    number = float(input("Enter a number: "))
    value = data / number
    print(value)

file_name = "variable.txt"

try : 
    main_code(file_name)
except FileNotFoundError:
    try :
        print("Handling by except FileNotFoundError")
        main_code("variable.txt")
    except ZeroDivisionError:
        print("Handling by except ZeroDivisionError")
        data = get_input_from_txt("variable.txt")
        print(f"User is trying to divide {data} by 0")
except ZeroDivisionError:
    print("Handling by except ZeroDivisionError")
    data = get_input_from_txt(file_name)
    print(f"User is trying to divide {data} by 0")
except:
    print("something went wrong")
else:
    print("Code exceuted sucessfully")
finally:
    print("Data cleaning done")

'''
output 
Enter a number: 110 
0.9090909090909091
Code exceuted sucessfully
Data cleaning done

Enter a number: 0
Handling by except ZeroDivisionError
User is trying to divide 100.0 by 0
Data cleaning done

'''
