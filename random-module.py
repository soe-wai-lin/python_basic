# import random
# random.seed(12)
# print(random.seed())
# random.seed(12)
# print(random.seed())

# from random import randint
# print(str(randint(0, 1))+ str(randint(0, 1)), end='')

# from random import randrange
# randrange(0, 20, 5)

# from random import randrange
# randrange(0, 1)

# from random import sample
# teachers = ('Park', 'Kin', 'Yoon')
# print(sample(teachers))

# from random import random, seed

# def random_seed(s):
#     seed(s)
#     return random()

# s = float(input("Enter a value: "))
# print(random_seed(s))

# import platform
# # print(platform.system())
# print(platform.python_version)

# number = [1, 2, 3]
# l = dir(number)
# d = dir()

from platform import python_version_tuple

for ver in python_version_tuple():
    print(ver, end=" ")