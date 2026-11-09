# #for module: my_tools
import my_tools as mt
print(mt.add(1,2))

from my_tools import add,greet
print(add(1,2))
greet('fangyan')

from my_tools import *
print(add(1,2))
greet('fangyan')
print(sub(2,1))


# #for package:my_package
import my_package.calc
print(my_package.calc.add(1, 2))

from my_package.calc import add
print(add(1,3))

from my_package import*
print(calc.add(1, 100))
greet.say_hallo('fy')

