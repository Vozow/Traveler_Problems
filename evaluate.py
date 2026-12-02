import numpy as np
import settings
import extra

"""Calcul de la distance final : Calcule la distance totale parcouru par un enfant"""
"""Paramètres : travel -> Trajet (ordre des villes) de l'enfant concerné"""
def calcul_final_distance(travel):
    travel = np.asarray(travel)
    return settings.distance[travel, np.roll(travel, -1)].sum()

"""Calcul des distances d'une génération : Calcule toutes les distances en une seule fois"""
"""Paramètres : generation -> Génération (tableau 2D des trajets)"""
def calcul_all_distances(generation):
    travels = np.asarray(generation)
    if settings.REFUEL_EVERY:
        return extra.distances_with_refuel(travels, settings.REFUEL_EVERY)
    return settings.distance[travels, np.roll(travels, -1, axis=1)].sum(axis=1)

"""Trie par meilleur : Organise la génération par la meilleur distance"""
"""Paramètres : generation -> Génération à trié"""
def order_by_best(generation):
    generation = np.asarray(generation)
    distances = calcul_all_distances(generation)
    order = np.argsort(distances)
    return generation[order], distances[order]