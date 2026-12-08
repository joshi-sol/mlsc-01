import random
import matplotlib.pyplot as plt

# fitness fucntion 
def fitness(x):
    return x ** 2 + 2 * x + 3

# generating initial population
population = [random.randint(0 , 31) for _ in range(6)]
overall_best = None
best_fitness_by_generation = []
average_fitness_by_generation = []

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

    best = max(population, key=fitness)
    fitness_values = [fitness(x) for x in population]
    best_fitness_by_generation.append(fitness(best))
    average_fitness_by_generation.append(sum(fitness_values) / len(fitness_values))
    if overall_best is None or fitness(best) > fitness(overall_best):
        overall_best = best

    print(f"Generation {generation + 1}: Best fitness = {fitness(best)} (x = {best})")

print(f"\nOverall best x: {overall_best}")
print(f"Overall best fitness: {fitness(overall_best)}")

generations = range(1, len(best_fitness_by_generation) + 1)
plt.plot(generations, best_fitness_by_generation, marker="o", label="Best fitness")
plt.plot(generations, average_fitness_by_generation, marker="o", label="Average fitness")
plt.xlabel("Generation")
plt.ylabel("Fitness")
plt.title("Genetic Algorithm Convergence")
plt.legend()
plt.grid(True)
plt.show()
 