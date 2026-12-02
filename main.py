import matplotlib.pyplot as plt
import numpy as np
import initialisation
import evaluate
import selection
import reproduction
import graphics
import settings
from evaluate import order_by_best

# -----------[ PREPARATION ]-----------
# Setup des villes et de leur distances
settings.coordinates = initialisation.create_cities_random(settings.NUMBER_OF_CITIES, settings.MIN_VALUE, settings.MAX_VALUE, settings.SEED)
#settings.coordinates = initialisation.create_cities_circle(settings.NUMBER_OF_CITIES, settings.RADIUS)
settings.distance = initialisation.calculate_routes()
gen = initialisation.create_generation_zero()
gen, dist = order_by_best(gen)
settings.max_y = dist[0] * 1.1

# -----------[ BOUCLE ]-----------
# Print pour visualiser
print("| INITIALISATION ---")
print("| Coordonnées Villes :")
for i in range(settings.NUMBER_OF_CITIES):
    print("     Ville ", i, " : ", settings.coordinates[i])
print("| Distance entre chaque villes :")
np.set_printoptions(precision=2, floatmode='fixed', suppress=True)
print(settings.distance)
print("| Génération 0 préparé...")
print()

# -----------[ CHOIX DU MODE ]-----------
print("| MODE DE GENERATION A CHOISIR ---")
print("| - 1 : ITERATION (réalise x nombre d'itéraiton)")
print("| - 2 : AMELIORATION (réalise autant d'itération que nécessaire pour s'améliorer)")
ans = input("| * Quel mode choissez vous (1 ou 2) ? ")

# -----------[ EXECUTION PRINCIPAL ]-----------
plt.ion()
graphics.init_graphics()

if ans == "1" :
    print("| ITÉRATION DE ", settings.NUMBER_OF_GENERATIONS, " GÉNÉRATIONS ---")

    i = 0
    for i in range(1, settings.NUMBER_OF_GENERATIONS + 1):
        parents = selection.selection_by_roulette_elite(gen, dist)
        new_gen = reproduction.new_generation_by_order_crossover(parents)
        gen, dist = evaluate.order_by_best(new_gen)
        if i % settings.PLOT_EVERY == 0:
            graphics.update_graphics(gen, dist, i)

    graphics.update_graphics(gen, dist, i)


if ans == "2" :
    print("| BOUCLE D'AMELIORATION ---")

    best = gen[0].copy()
    best_dist = dist[0]
    i = 0
    i_no_update = 0

    while i_no_update < settings.UPDATE_CEILLING :
        parents = selection.selection_by_roulette_elite(gen, dist)
        new_gen = reproduction.new_generation_by_order_crossover(parents)
        gen, dist = evaluate.order_by_best(new_gen)
        i += 1

        improved = dist[0] < best_dist
        if improved :
            best = gen[0].copy()
            best_dist = dist[0]
            i_no_update = 0
        else :
            i_no_update += 1

        if i % settings.PLOT_EVERY == 0:
            graphics.update_graphics(gen, dist, i)

    graphics.update_graphics(gen, dist, i)

plt.ioff()
plt.show()
print("| Solution : ", gen[0])
print("| Distance : ", dist[0])
