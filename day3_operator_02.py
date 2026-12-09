#operator - used to perform operation on values and variables

#Arithmetic operator - used to perform mathematical operations like addition, subtraction, multiplication, division etc +, -, *, /, %, **, // 
print("Arithmetic Operators")
vol_1 = 10
vol_2 = 20
print("Addition of vol_1 and vol_2 is: ", vol_1 + vol_2)
print("Subtraction of vol_1 and vol_2 is: ", vol_1 - vol_2)
print("Multiplication of vol_1 and vol_2 is: ", vol_1 * vol_2)
print("Division of vol_1 and vol_2 is: ", vol_1 / vol_2)
print("Modulus of vol_1 and vol_2 is: ", vol_1 % vol_2)
vol_1 =2
vol_2=3
print("Exponent of vol_1 and vol_2 is: ", vol_1 ** vol_2)
print("Floor division of vol_1 and vol_2 is: ", vol_1 // vol_2)
#relational operator - used to compare values and variables < , <= , > , >= , == , !=
print("Relational Operators")
vol_1 = 10
vol_2 = 20
print("Is vol_1 less than vol_2? ", vol_1 < vol_2)
print("Is vol_1 less than or equal to vol_2? ", vol_1 <= vol_2)
print("Is vol_1 greater than vol_2? ", vol_1 > vol_2)
print("Is vol_1 greater than or equal to vol_2? ", vol_1 >= vol_2)
print("Is vol_1 equal to vol_2? ", vol_1 == vol_2)
print("Is vol_1 not equal to vol_2? ", vol_1 != vol_2)  
#logical operator - used to combine conditional statements and return boolean values True or False 
#  AND , OR , NOT
vol_1 = 10
vol_2 = 20
print("Logical Operators")
print("Is vol_1 less than vol_2 AND vol_1 greater than 5? ", vol_1 < vol_2 and vol_1 > 5)
print("Is vol_1 less than vol_2 OR vol_1 greater than 5? ", vol_1 < vol_2 or vol_1 > 5)
print("Is vol_1 NOT less than vol_2? ", not(vol_1 < vol_2))
#Bitwise operator - used to perform bit level operations on values and variables & , | , ^ , ~ , << , >>    
vol_1 = 10
vol_2 = 20
print("Bitwise Operators")
print("Bitwise AND of vol_1 and vol_2 is: ", vol_1 & vol_2)
print("Bitwise OR of vol_1 and vol_2 is: ", vol_1 | vol_2)
print("Bitwise XOR of vol_1 and vol_2 is: ", vol_1 ^ vol_2)
print("Bitwise NOT of vol_1 is: ", ~vol_1)
print("Bitwise left shift of vol_1 by 2 is: ", vol_1 << 2)
print("Bitwise right shift of vol_1 by 2 is: ", vol_1 >> 2)
#assignment operator - used to assign values to variables = , += , -= , *= , /= , %= , **= , //=    
vol_1 = 10
vol_2 = 20
print("Assignment Operators")
vol_1 += vol_2  
print("vol_1 after addition is: ", vol_1)
vol_1 -= vol_2      
print("vol_1 after subtraction is: ", vol_1)
vol_1 *= vol_2  
print("vol_1 after multiplication is: ", vol_1)
vol_1 /= vol_2
print("vol_1 after division is: ", vol_1)
vol_1 %= vol_2
print("vol_1 after modulus is: ", vol_1)
vol_1 **= vol_2
print("vol_1 after exponent is: ", vol_1)
vol_1 //= vol_2
print("vol_1 after floor division is: ", vol_1)
#ternary operator - used to evaluate a condition and return a value based on the result of the condition. It is also known as conditional operator. The syntax is: value_if_true if condition else value_if_false   
vol_1 = 10
vol_2 = 20
print("Ternary Operator")
result = "vol_1 is greater than vol_2" if vol_1 > vol_2 else "vol_1 is less than or equal to vol_2"
print(result)

#Identity operator - used to compare the memory location of two objects is , is not
vol_1 = 10
vol_2 = 20
print("Identity Operators")
print("Is vol_1 the same object as vol_2? ", vol_1 is vol_2)
print("Is vol_1 not the same object as vol_2? ", vol_1 is not vol_2)    
