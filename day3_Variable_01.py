a=3
print(id(a))
a = "hello world"
print(id(a))
print(type(a))

# if the variable has same value it point to same memory location
print("if the variable has same value it point to same memory location")

per_a = per_b = per_c = 0
 
print(per_a)
print(id(per_a))
print(per_b)
print(id(per_b))
print(per_c)
print(id(per_c))

#different value different memory location 
print("different value different memory location")
per_a = 1
print(per_a)
print(id(per_a))    
per_b = 2
print(per_b)
print(id(per_b))
per_c = 3
print(per_c)
print(id(per_c))

# delete from the memory location 
#del per_a
#print(per_a) # this will give error because per_a is deleted from memory location

print(("*"*10))
#delete from the memory location when you define the 2 variables with same value
per_a = per_b = 10  
print(per_a)
print(id(per_a))
print(per_b)
print(id(per_b))
del per_a
#print(per_a) # this will give error because per_a is deleted from memory location   ]
print(per_b) # this will print the value of per_b because it is not deleted from memory location    
print(id(per_b)) # this will print the memory location of per_b because it is not deleted from memory location  
