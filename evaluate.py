import settings

"""Calcul de la distance final : Calcule la distance totale parcouru par un enfant"""
"""Paramètres : travel -> Trajet (ordre des villes) de l'enfant concercené, distance -> Distance entre les villes"""
def calcul_final_distance(travel):
    final_distance = 0
    for i in range(len(travel) - 1):
        final_distance += settings.distance[travel[i], travel[i+1]]
    final_distance += settings.distance[travel[-1], travel[0]]
    return final_distance

"""Trie par meilleur : Organise la liste des enfants par la meilleur distance"""
"""Paramètres : generation -> Génération à trié"""
def order_by_best(generation):
    return sorted(generation, key=calcul_final_distance)