#Think of a Phone object. It has a brand you can read directly,
#  a battery level you’re expected to read through a method, 
# and a volume that Python stores under a different name.

class Phone:
    def __init__(self):
        self.brand = "Apple"       # Public
        self._battery = 80        # Internal by convention
        self.__volume = 5         # Private-style

    def get_battery(self):
        return self._battery

    def get_volume(self):
        return self.__volume


phone = Phone()
# Public 
'''
use a phone.brand directly .the class makes the attribute for normal use
'''
print(phone.brand) # Apple 

# Internal bt convention  _battery
'''
The single underscore is a message to other programmers:
 “This is for the class’s internal use.” 
Python still lets you access it directly.
'''
print(phone.get_battery())  # 80 — intended way
print(phone._battery)      # 80 — also works

#private style _volume
'''
The double underscore makes Python rewrite __volume to _Phone__volume. 
Inside the Phone class, get_volume() can use self.__volume because 
Python rewrites that reference too. This is name mangling.
'''
print(phone.get_volume())   # 5
print(phone._Phone__volume) # 5 — Python's rewritten name
print(phone.__volume)       # AttributeError

'''
Spelling inside the class	    What happens outside the class?
------------------------        -------------------------------
self.brand	                    phone.brand works and is intended for direct use.
self._battery	                phone._battery works, but the underscore 
                                signals internal use.
self.__volume	                phone.__volume raises AttributeError. 
                                The stored name is _Phone__volume.
'''