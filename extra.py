import numpy as np
import settings

"""Ajout des refuels : Renvoie le trajet avec un retour à la ville de départ toutes les n villes"""
"""Paramètres : travel -> Trajet, n -> Nombre de villes entre chaque refuel"""
def add_refuel(travel, n):
    result = []
    for i, city in enumerate(travel):
        result.append(city)
        if (i + 1) % n == 0 and i < len(travel) - 1:
            result.append(travel[0])
    return np.array(result)

"""Distance avec refuel : Distance totale d'un trajet, refuels compris (retour au départ à la fin inclus)"""
"""Paramètres : travel -> Trajet, n -> Nombre de villes entre chaque refuel"""
def distance_with_refuel(travel, n):
    full_travel = add_refuel(travel, n)
    total = 0
    for i in range(len(full_travel)):
        city = full_travel[i]
        next_city = full_travel[(i + 1) % len(full_travel)]
        total += settings.distance[city][next_city]
    return total

"""Distances avec refuel : Distance de chaque trajet d'une génération"""
"""Paramètres : generation -> Génération (liste des trajets), n -> Nombre de villes entre chaque refuel"""
def distances_with_refuel(generation, n):
    return np.array([distance_with_refuel(travel, n) for travel in generation])
