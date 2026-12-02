import numpy as np
import evaluate
import settings

rng = np.random.default_rng(settings.SEED)

"""Selection par rang : Sélectionné les meilleurs enfants pour qu'ils deviennent parents"""
"""Paramètres : generation -> Génération à reproduire"""
def selection_by_rank(generation):
    return generation[:len(generation)//2].copy()

"""Calcul des probabilités : Poids inversement proportionnels à la distance"""
"""Paramètres : generation -> Génération à reproduire"""
def probabilities_from_generation(generation, distances=None):
    if distances is None:
        distances = evaluate.calcul_all_distances(generation)
    generation_weight = 1 / distances
    return generation_weight / generation_weight.sum()

"""Selection par roulette : Sélectionné aléatoire les enfants avec des poids en fonction de leur efficacité pour qu'ils deviennent parents"""
"""Paramètres : generation -> Génération à reproduire"""
def selection_by_roulette(generation):
    probabilities = probabilities_from_generation(generation)
    return generation[rng.choice(len(generation), size=len(generation)//2, p=probabilities)]

"""Selection par roulette avec élitisme : Sélectionné aléatoire les enfants avec des poids en fonction de leur efficacité pour qu'ils deviennent parents et garde les x premiers"""
"""Paramètres : generation -> Génération à reproduire"""
def selection_by_roulette_elite(generation, distances=None):
    probabilities = probabilities_from_generation(generation, distances)
    selected = rng.choice(len(generation), size=len(generation)//2-settings.ELITISM_PICK, p=probabilities)
    return np.concatenate((generation[:settings.ELITISM_PICK], generation[selected]), axis=0)

