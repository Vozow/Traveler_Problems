import math
import matplotlib.pyplot as plt
import numpy as np
import random as rand

# -----------[ CONSTANTE ]-----------
NUMBER_OF_CITIES = 50   # - Nombre de villes à parcourir
GENERATION_SIZE = 100   # - Taille cible pour chaque génération
ELITISM_PICK = 1        # - Nombre de parents chosis par élitisme

# -----------[ PREPARATION ]-----------
# Setup des villes et de leur distances
coordinates = {}
for i in range(NUMBER_OF_CITIES):
    coordinates[i] = (rand.randint(0, 50), rand.randint(0, 50))

distance = np.zeros((NUMBER_OF_CITIES, NUMBER_OF_CITIES))
for i in range(NUMBER_OF_CITIES):
    for j in range(NUMBER_OF_CITIES):
        if i == j:
            distance[i][j] = 0
        else:
            distance[i][j] = math.sqrt( (coordinates[i][0]-coordinates[j][0] )**2 + (coordinates[i][1]-coordinates[j][1])**2 )

# Génération initial
gen = {1 : []}

for i in range(GENERATION_SIZE):
    cities = []
    for j in range(NUMBER_OF_CITIES):
        cities.append(j)
    child = []
    for j in range(NUMBER_OF_CITIES):
        child.append(cities[rand.randint(0, len(cities)-1)])
        cities.remove(child[j])
    gen[1].append(child)


# -----------[ FONCTION EVALUATION, TRIE ET AFFICHAGE ]-----------
# Calcul de la distance parcourue par chaque chemin
def calcul_final_distance(travel):
    final_distance = 0
    for i in range(NUMBER_OF_CITIES - 1):
        final_distance += distance[travel[i], travel[i+1]]
    return final_distance


# Ordonne par les meilleurs chemins la génération
def order_by_best(generation):
    ordered_generation = [generation[1]]
    for i in range(len(generation)):
        for j in range(len(ordered_generation)):
            if calcul_final_distance(generation[i]) < calcul_final_distance(ordered_generation[j]) :
                ordered_generation.insert(j, generation[i])
                break
        if generation[i] not in ordered_generation:
            ordered_generation.append(generation[i])
    return ordered_generation

# Créer un graphique représentant le chemin
def  create_graphics(cities_coordinates, travel):
    coords_x = [coords[0] for coords in cities_coordinates.values()]
    coords_y = [coords[1] for coords in cities_coordinates.values()]
    travel_x = [cities_coordinates[num_city][0] for num_city in travel]
    travel_y = [cities_coordinates[num_city][1] for num_city in travel]
    plt.plot(
        travel_x,
        travel_y,
        color="orange",
        linestyle="--",
        linewidth=1,
        zorder=1
    )
    plt.scatter(
        coords_x,
        coords_y,
        color="b",
        marker="v",
        s=50,
        zorder=2,
        label="Villes",
    )
    plt.show()

# -----------[ SELECTION ]-----------
# Selection par meilleurs éléments
def selection_by_rank(generation):
    generation_sorted = order_by_best(generation)
    parents = generation_sorted[:GENERATION_SIZE//2]
    return parents

# Selection par roulette
def selection_by_roulette(generation):
    generation_sorted = order_by_best(generation)
    generation_weight = []
    for i in range(len(generation_sorted)):
        generation_weight.append(1/calcul_final_distance(generation_sorted[i]))
    parents = rand.choices(generation_sorted, weights=generation_weight, k=GENERATION_SIZE//2)
    return parents

# Selection par roulette avec elitisme
def selection_by_roulette_elite(generation):
    generation_sorted = order_by_best(generation)
    generation_weight = []
    for i in range(len(generation_sorted)):
        generation_weight.append(1/calcul_final_distance(generation_sorted[i]))
    parents = generation_sorted[:ELITISM_PICK]
    parents += rand.choices(generation_sorted[ELITISM_PICK:], weights=generation_weight, k=GENERATION_SIZE//2-10)
    return parents

# -----------[ REPRODUCTION ]-----------
# Reproduction de toute la generation par Order Crossover
def reproduction_generation_order_crossover(parents):
    new_generation = []
    parents_weight = []
    for i in range(len(parents)):
        parents_weight.append(1/calcul_final_distance(parents[i]))
    for i in range(GENERATION_SIZE):
        parent1, parent2 = rand.choices(parents, weights=parents_weight, k=2)
        while parent1 == parent2:
            parent2 = rand.choices(parents, weights=parents_weight, k=1)
        new_generation.append(reproduction_order_crossover(parent1, parent2))
    return new_generation

# Reproduction de deux éléments par Order Crossover
def reproduction_order_crossover(parent1, parent2):
    cut1 = rand.randint(1, NUMBER_OF_CITIES-1)
    cut2 = rand.randint(cut1, NUMBER_OF_CITIES-1)
    children = []
    children += parent1[:cut1] + parent2[cut1:cut2] + parent1[cut2:]
    cities_visited = []
    cities_missing = list(range(NUMBER_OF_CITIES))
    index_doubled = []
    for i in range(len(children)):
        if children[i] in cities_visited:
            index_doubled.append(i)
        else :
            cities_missing.remove(children[i])
    for i in index_doubled:
        children.pop(i)
    return children

# Print pour visualiser
print("| Coordonnées Villes :")
for i in range(NUMBER_OF_CITIES):
    print("     Ville ", i, " : ", coordinates[i])

print("| Distance entre chaque villes :")
np.set_printoptions(precision=2, floatmode='fixed', suppress=True)
print(distance)

print("| Génération 1 de chemin non rangé")
for i in range(len(gen[1])):
    print("     Chemin ", i, " : ", calcul_final_distance(gen[1][i]), "km")

print("| Génération 1 de chemin rangé")
gen_sorted = order_by_best(gen[1])
for i in range(len(gen_sorted)):
    print("     Chemin ", i, " : ", calcul_final_distance(gen_sorted[i]), "km")

print("| Selection par rang : ")
print(selection_by_rank(gen[1]))
print(len(selection_by_rank(gen[1])))

print("| Selection par roulette : ")
print(selection_by_roulette(gen[1]))
print(len(selection_by_roulette(gen[1])))

print("| Selection par roulette elitisme : ")
print(selection_by_roulette_elite(gen[1]))
print(len(selection_by_roulette_elite(gen[1])))

create_graphics(coordinates, gen_sorted[0])
