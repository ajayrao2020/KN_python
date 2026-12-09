#String Operations 27 th Sept 2026
#membership ( in/ not in)
# check if a sbustring exist within a string or not , output--> booleans
#example 
name = "Data Science"
print('data' in name ) # False 
print('Data' in name ) #True

#name.loweercase() , name.uppercase(), name.capitalize(), name.title()
print(name.title())

#name.count() , 
print(name.lower().count("a"))
#name.find() # return index of first match 
#name.startswith("a") , name.endwith("b")
#cleaning and replacing 
new_text = " hello how are you!"
new_text = new_text.strip()

#replacing 
new_text.replace("!", " ")

#Split and join 
# split will create a  list 
new_text.split(",") # you can give , as a delimiter but by default it is space.

#join only wit string 
word_list = ['hello' ,  'how ', 'are', 'you']
print(" ".join(word_list))

# string formatting 
#str() , f-strings 
#print (f" my name is {name}") # name is variable 
# .format() , .isalpha() , .isdigit() , .isspace() , .isalnum()
