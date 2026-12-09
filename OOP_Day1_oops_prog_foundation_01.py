# step 1  - Class -level 0
'''
class Character:   # First Char should be Caps
    pass
# step 2 - use the class 


    def print_detail(self):
        print("this is a function inside class Character")

instances = Character()
instances.print_detail()

'''
# Step 1 - class -level 1
class SmartPhone:
    def __init__(self,var):
        self.var = var 
        print(id(var))
        print(id(self.var))
    def abc(self):
        print(self.var)
        print(id(self.var))

object = SmartPhone(var=123)
object.abc()
