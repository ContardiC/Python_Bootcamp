import random
rand_num = random.randint(1,10)
print(rand_num)
rand_num_0_to_1 = random.random()
print(rand_num_0_to_1)
random_float = random.uniform(1, 10)
print(random_float)
rand_coin = random.randint(0, 1)
if rand_coin == 0:
    print("Heads")
else:
    print("Tails")