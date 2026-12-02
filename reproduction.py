import numpy as np
import evaluate
import settings
import mutation

rng = np.random.default_rng(settings.SEED)

"""Création d'une nouvelle génération par CrossOver : Créer une toute nouvelles générations par la méthode OrderCrossover"""
"""Paramètres : parents -> Parents sélectionné au préalable"""
def new_generation_by_order_crossover(parents):
    n_parents = len(parents)
    elite = min(settings.ELITISM_PICK, n_parents, settings.GENERATION_SIZE)

    new_generation = np.empty((settings.GENERATION_SIZE, settings.NUMBER_OF_CITIES), dtype=np.int32)
    new_generation[:elite] = parents[:elite]

    parents_weight = 1 / evaluate.calcul_all_distances(parents)
    parents_weight = parents_weight / parents_weight.sum()

    m = settings.GENERATION_SIZE - elite
    parent1 = rng.choice(n_parents, size=m, p=parents_weight)
    parent2 = rng.choice(n_parents, size=m, p=parents_weight)
    same = parent1 == parent2
    while same.any():
        parent2[same] = rng.choice(n_parents, size=same.sum(), p=parents_weight)
        same = parent1 == parent2
    mutate = rng.random(m) < settings.MUTATION_RATE

    for k in range(m):
        child = reproduction_order_crossover(parents[parent1[k]], parents[parent2[k]])
        if mutate[k]:
            match settings.MUTATION_MODE :
                case "switch" :
                    child = mutation.mutation_echange(child)
                case "2opt" :
                    child = mutation.mutation_2opt(child)
                case "3opt" :
                    child = mutation.mutation_3opt(child)
        new_generation[elite + k] = child

    return new_generation

"""Reproduction de deux parents : Créer un nouvelle enfant à partir de deux parents par la méthode OrderCrossover"""
"""Paramètres : parent1, parent2 -> Les deux parents choisis pour la reproduction"""
def reproduction_order_crossover(parent1, parent2):
    n = settings.NUMBER_OF_CITIES

    while True:
        cut1 = rng.integers(0, n)
        cut2 = rng.integers(cut1 + 1, n + 1)
        if cut2 - cut1 < n:
            break

    children = np.full(n, -1, dtype=np.int32)
    children[cut1:cut2] = parent1[cut1:cut2]

    parent2_cities = np.concatenate((parent2[cut2:], parent2[:cut2]))
    children_set = np.zeros(n, dtype=bool)
    children_set[children[cut1:cut2]] = True
    parent2_cities = parent2_cities[~children_set[parent2_cities]]

    position = 0
    i = cut2 % n
    while position < len(parent2_cities):
        if children[i] == -1:
            children[i] = parent2_cities[position]
            position += 1
        i = (i + 1) % n

    return children
