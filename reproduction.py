import random as rand
import evaluate
import settings

"""Création d'une nouvelle génération par CrossOver : Créer une toute nouvelles générations par la méthode OrderCrossover"""
"""Paramètres : parents -> Parents selectionné au préalable"""
def new_generation_by_order_crossover(parents):
    new_generation = []
    parents_weight = []

    new_generation.append(parents[0])
    for i in range(len(parents)):
        parents_weight.append(1/evaluate.calcul_final_distance(parents[i]))
    for i in range(settings.GENERATION_SIZE-1):
        parents_selected = rand.choices(parents, weights=parents_weight, k=2)
        while parents_selected[0] == parents_selected[1]:
            parents_selected[1] = rand.choices(parents, weights=parents_weight, k=1)[0]
        new_generation.append(reproduction_order_crossover(parents_selected[0], parents_selected[1]))

    return new_generation

"""Reproduction de deux parents : Créer un nouvelle enfant à partir de deux parents par la méthode OrderCrossover"""
"""Paramètres : parent1, parent2 -> Les deux parents choisis pour la reproduction"""
def reproduction_order_crossover(parent1, parent2):
    cut1 = rand.randint(1, settings.NUMBER_OF_CITIES-1)
    cut2 = rand.randint(cut1, settings.NUMBER_OF_CITIES-1)

    children = [-1] * settings.NUMBER_OF_CITIES
    children[cut1:cut2] = parent1[cut1:cut2]

    parent2_cities = parent2[cut2:] + parent2[:cut2]
    children_set = set(children)
    parent2_cities = [x for x in parent2_cities if x not in children_set]

    i = cut2
    while parent2_cities:
        if children[i] == -1:
            children[i] = parent2_cities.pop(0)
        i = (i + 1) % settings.NUMBER_OF_CITIES

    return children