import matplotlib.pyplot as plt
import numpy as np
import evaluate
import settings

"""Création du graphique trajet : Créer un graphique montrant le chemin utiliser par l'enfant choisis"""
"""Paramètres : travel -> Enfant choisis (ordre des villes), generation_number -> Numéro de la génération pour l'affichage"""
def  create_travel_graphic(travel, generation_number):
    coords_x = [coords[0] for coords in settings.coordinates.values()]
    coords_y = [coords[1] for coords in settings.coordinates.values()]
    final_travel = travel + [travel[0]]
    travel_x = [settings.coordinates[num_city][0] for num_city in final_travel]
    travel_y = [settings.coordinates[num_city][1] for num_city in final_travel]
    plt.title(f"Chemin du meilleur de la generation {generation_number}")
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

"""Création du graphique classement : Créer un graphique montrant le classement et les distances de la génération actuel"""
"""Paramètres : generation -> Génération choisis, generation_number -> Numéro de la génération pour l'affichage"""
def create_generation_graphic(generation, generation_number):
    generation_result = [evaluate.calcul_final_distance(x) for x in generation]
    position = range(10)
    bars = plt.bar(position, generation_result[:10], color='goldenrod')
    plt.bar_label(bars, padding=5, rotation=90, fontsize=10, color='black')
    plt.ylim(0, 1500)
    plt.xticks(np.arange(0, 11, 1))
    plt.yticks(np.arange(0, 1501, 100))
    plt.xlabel("Generation Position")
    plt.ylabel("Distance")
    plt.title(f"Best of Generation {generation_number}")

"""Création du graphique global : Créer la fenêtre avec les deux graphiques"""
"""Paramètres : generation -> Génération choisis, generation_number -> Numéro de la génération pour l'affichage"""
def create_graphics(generation, generation_number):
    plt.clf()
    plt.subplot(1, 2, 1)
    create_travel_graphic(generation[0], generation_number)
    plt.subplot(1, 2, 2)
    create_generation_graphic(generation, generation_number)
    plt.pause(0.01)
