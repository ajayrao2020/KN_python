#same program of procedural programming in Oops

class Character:
    def __init__(self,name,health):
        self.name = name
        self.health = health 
    def take_damage(self, amount):
        self.health -= amount
    def stats(self):
        print(f"{self.name} has {self.health} point left")
'''
player1=Character("Ajay", 100)
player2=Character("ALan", 90)
player3=Character("shyvon", 95)
player1.take_damage(20)
player2.take_damage(30)
player3.take_damage(10)
player1.stats()
player2.stats()
player3.stats()
'''