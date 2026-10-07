import random as rand
import numpy as np
import math
import settings

"""Création de ville : Créer un nombre de villes placés par coordonnées x, y"""
def create_cities() :
    settings.coordinates = {}
    for i in range(settings.NUMBER_OF_CITIES):
        settings.coordinates[i] = (rand.randint(0, 50), rand.randint(0, 50))
    return settings.coordinates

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
    gen = {0 : []}
    cities = list(range(settings.NUMBER_OF_CITIES))

    for i in range(settings.GENERATION_SIZE):
        child = rand.sample(cities, len(cities))
        gen[0].append(child)
    return gen
