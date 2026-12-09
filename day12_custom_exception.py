# custom Exceptions

class AgevalueShouldBeNumber(Exception):
    pass


def go_club(age,has_id=False):
    if type(age) == int:
        if has_id:
            return True
        else: 
            return False
    else:
        raise AgevalueShouldBeNumber ("Age should be Number")



age = float(input("Enter your age : "))
try : 
    value = go_club(age, True)
except AgevalueShouldBeNumber as e:
    print(e)
    age = int(age)
    value = go_club(age, True)
except Exception as e:
    value = 0
    print("Default Exception")
print(value)