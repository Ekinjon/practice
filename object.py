'''OBJECTS
(1) What is the object 
(2) Iterable objects & Range
(3) Dictionary
(4) Error handlin system
'''

import array  # package/module
import math
from math import ceil, asin  # only ceiland asim
print("===== What is the object========= ")
# An object has state and method properties
# In Python everythin is object

print(type("Hello World"))
print(type(100))
print(type(True))
print(type(array))
print(type(math))

# Paradigma>Functional Programing & OOP
# OOP  has 4 Concepts>Abstraction | Encapsulation | Inheritence | Polimorphism
result = math.ceil(107.7)  # CALL
print("result:", result)

result2 = math.factorial(4)
print("result2:", result2)

result3 = math.asin(0.4)
print("result3:", result3)


print("========Error handlin system ========")

car_dict = dict(name="Toyota", year="2026", electric=True)

try:
    print("passed here")
    result = car_dict["origin"]
    print("result:", result)
except KeyError as err:
    print("no origin:", err)
else:
    print("everythink ok")
finally:
    print("it work")
