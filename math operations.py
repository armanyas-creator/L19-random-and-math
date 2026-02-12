import math
import random

print("the floor and ceiling value of 23.56 are "+  str(math.ceil (23.56)) +" and "+  str(math.floor (23.56)))


x=10
y=-15
print("the value of x after copying the sign from y is ",str(math.copysign(x,y)))


print(abs(-10))
print(math.fabs(-10))

random.random()
random.seed(42)
print(random.randint(1,10))


print(random.choice("Armanya"))