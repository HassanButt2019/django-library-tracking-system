import random
rand_list = [random.randint(1,20) for _ in range(10)]

list_comprehension_below_10 = [element for element in rand_list if element < 10]

list_comprehension_below_10 = list(filter(lambda element : element < 10 , rand_list))