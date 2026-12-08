import random

# fitness fucntion 
def fitness(x):
    return x ** 2 + 2 * x + 3

# generating initial population
population = [random.randint(0 , 31) for _ in range(6)]

#Genetic Algorithm
for generation in range(20):
    # selection
    population.sort(key = fitness , reverse=True)
    parents = population[0 : 2]

    # crossover
    p1 = format(parents[0] , '05b')
    p2 = format(parents[1] , '05b')

    child = p1[0:2] + p2[2:]
    child = int(child , 2)

    # mutation , 1 bit flip
    if random.random() < 0.1:
        bit = random.randint(0 , 4)
        child = child ^ (1 << bit)

    # next generation
    population = parents + [child] + [random.randint(0 , 31) for _ in range(3)]

best = max(population , key = fitness)

print(f"Best x : {best}")
print(f"Maximum fitness : {fitness(best)}")