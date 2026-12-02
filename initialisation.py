import numpy as np
import random
import math
import settings


"""Création de ville par graine aléatoire : Créer un nombre de villes placés par coordonnées x, y"""
def create_cities_random(n, min_value, max_value, seed) :
    rng = np.random.default_rng(seed)
    return rng.uniform(min_value, max_value + 1, size=(n, 2))

"""Création de ville en forme de cercle : Créer un nombre de villes placés en cercle par de coordonnées x, y"""
def create_cities_circle(n, radius) :
    cx, cy = radius + 1.0, radius + 1.0
    cities = []

    for i in range(n):
        angle = 2 * math.pi * i / n
        x = cx + radius * math.cos(angle)
        y = cy + radius * math.sin(angle)
        cities.append((round(x, 6), round(y, 6)))

    random.shuffle(cities)

    return np.array(cities)

"""Calcul des routes: Calcul la distance entre chaque villes et les stocks une matrice"""
def calculate_routes() :
    distance = np.zeros((settings.NUMBER_OF_CITIES, settings.NUMBER_OF_CITIES))
    for i in range(settings.NUMBER_OF_CITIES):
        for j in range(settings.NUMBER_OF_CITIES):
            if i == j:
                distance[i][j] = 0
            else:
                distance[i][j] = math.sqrt( (settings.coordinates[i][0]-settings.coordinates[j][0] )**2 + (settings.coordinates[i][1]-settings.coordinates[j][1])**2 )
    return distance

"""Création de la génération zero : Créer une nouvelle génération totalement aléatoire"""
def create_generation_zero() :
    rng = np.random.default_rng(settings.SEED)
    gen = np.empty((settings.GENERATION_SIZE, settings.NUMBER_OF_CITIES), dtype=np.int32)

    for i in range(settings.GENERATION_SIZE):
        gen[i] = rng.permutation(settings.NUMBER_OF_CITIES)
    return gen
