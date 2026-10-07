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
settings.coordinates = initialisation.create_cities()
settings.distance = initialisation.calculate_routes()
gen = initialisation.create_generation_zero()
gen[0] = order_by_best(gen[0])

# -----------[ BOUCLE ]-----------
# Print pour visualiser
print("INITIALISATION ---")
print("| Coordonnées Villes :")
for i in range(settings.NUMBER_OF_CITIES):
    print("     Ville ", i, " : ", settings.coordinates[i])
print("| Distance entre chaque villes :")
np.set_printoptions(precision=2, floatmode='fixed', suppress=True)
print(settings.distance)
print("| Génération 0 préparé...")

print("ITÉRATION DE ", settings.NUMBER_OF_GENERATIONS, " GÉNÉRATIONS ---")
plt.ion()
plt.figure(figsize=(12.0, 5.0))

for i in range(1, settings.NUMBER_OF_GENERATIONS):
    parents = selection.selection_by_roulette_elite(gen[i-1])
    gen[i] = reproduction.new_generation_by_order_crossover(parents)
    gen[i] = evaluate.order_by_best(gen[i])
    if i%100 == 0:
        graphics.create_graphics(generation=gen[i], generation_number=i)

plt.ioff()
plt.show()