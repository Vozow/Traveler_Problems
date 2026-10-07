import random as rand
import evaluate
import settings

"""Selection par rang : Selectionne les meilleurs enfants pour qu'ils deviennent parents"""
"""Paramètres : generation -> Génération à reproduire"""
def selection_by_rank(generation):
    parents = generation[:len(generation)//2]
    return parents

"""Selection par rang : Selectionne aléatoire les enfants avec des poids en fonction de leur efficacité pour qu'ils deviennent parents"""
"""Paramètres : generation -> Génération à reproduire"""
def selection_by_roulette(generation):
    generation_weight = [1 / evaluate.calcul_final_distance(x) for x in generation]
    parents = rand.choices(generation, weights=generation_weight, k=len(generation)//2)
    return parents

"""Selection par rang : Selectionne aléatoire les enfants avec des poids en fonction de leur efficacité pour qu'ils deviennent parents et garde les x premiers"""
"""Paramètres : generation -> Génération à reproduire"""
def selection_by_roulette_elite(generation):
    generation_weight = [1 / evaluate.calcul_final_distance(x) for x in generation]
    parents = generation[:settings.ELITISM_PICK]
    parents += rand.choices(generation, weights=generation_weight, k=len(generation)//2-settings.ELITISM_PICK)
    return parents