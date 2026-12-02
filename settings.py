import numpy as np

# -----------[ CONSTANTE ]-----------
SEED = 67 # - Graine d'aléatoire
NUMBER_OF_CITIES = 50   # - Nombre de villes à parcourir
RADIUS = 10 # - Rayon de cercle si génération de villes en cercle
MIN_VALUE = 1 # - Valeur min des coordonnées
MAX_VALUE = 100 # - Valeur max des coordonnées
GENERATION_SIZE = 100   # - Taille cible pour chaque génération
NUMBER_OF_GENERATIONS = 500000 # - Nombre de générations à faire
ELITISM_PICK = 2        # - Nombre de parents choisis par élitisme
UPDATE_CEILLING = 500 # - Nombre d'itération sans update
MUTATION_RATE = 0.2
MUTATION_MODE = "3opt"
PLOT_EVERY = 1
REFUEL_EVERY = 5 # - Retour à la ville de départ toutes les x villes

# -----------[ VARIABLE ]-----------
coordinates = np.empty((0, 2))
distance = None
max_y = 0