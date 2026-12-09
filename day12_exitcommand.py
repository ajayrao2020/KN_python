# exit command gracefully closes 
# if you want to exit gracefully 
import os
for i in range(0,100):
    if i == 50:
        #break
        os._exit(0)
    print(i)

print("after Loop")

# difference between the break and exit
# break with be from the loop
# exit will break from the program 
# you can  use import sys and replace it sys.exit()

import sys
for i in range(0,100):
    if i == 50:
        #break
        sys.exit()
    print(i)

print("after Loop")

