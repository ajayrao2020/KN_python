c1_name = "Ajay"
c1_health  = 100
c2_name = "Alan"
c2_health = 90

def take_damage(health,amount):
    new_health = health - amount
    return new_health

c1_health = take_damage(c1_health, 20)
c2_health = take_damage(c2_health, 30)

print(f"{c1_name} has {c1_health} point left")
print(f"{c2_name} has {c2_health} point left")