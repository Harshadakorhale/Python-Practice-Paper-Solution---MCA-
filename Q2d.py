import random
print(random.random())
print(random.randint(1, 10))
print(random.randrange(1, 10, 2))
print(random.choice([10, 20, 30, 40]))
lst = [1, 2, 3, 4, 5]
random.shuffle(lst)
print(lst)
