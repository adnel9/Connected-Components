#!/usr/bin/env python3
"""
compute sizes of all connected components.
sort and display.
"""
from sys import argv

k = 2 #dimension des points, donc on construira des 2DTree
# on utilise des tuples au lieu de la classe Point pour optimiser l'algorithme

class KDTree:
    """
    KDtree, où on va stocker les points
    """
    def __init__(self, points):
        def construction_KDTree(points, profondeur):
            """
            On construit recursivement la KDTree
            """
            if not points:
                return None
            # on calcule la dimension qui sera considérée pour diviser le plan à la profondeur profondeur
            axe = profondeur % k

            # on cherche le point optimale pour diviser le plan : la median
            points.sort(key=lambda p: p[axe])

            indice_mediane = len(points) // 2
            # On construit les sous arbres gauche et droite récursivement
            return (
                points[indice_mediane],
                construction_KDTree(points[:indice_mediane], profondeur+1),
                construction_KDTree(points[indice_mediane+1:], profondeur+1)
            )

        self.root = construction_KDTree(points, profondeur=0)


    def recherche_voisins(self, point, rayon):
        """
        cherche les point qui se trouvent dans le disque de centre "point" et de rayon "rayon"
        """
        ray_2 = rayon**2 # pour éviter de calculer le carrée à chaque fois
        def recherche_sous_arbre(noeud, centre, ray_2, profondeur=0):
            if not noeud:
                return []

            voisins_trouvés = []
            if (centre[0] - noeud[0][0])**2 + (centre[1] - noeud[0][1])**2 <= ray_2:
                voisins_trouvés.append(noeud[0])

            axe = profondeur % k
            if noeud[1] and centre[axe] - rayon <= noeud[0][axe]:
                voisins_trouvés+=(recherche_sous_arbre(noeud[1], centre, ray_2, profondeur+1))

            if noeud[2] and centre[axe] + rayon >= noeud[0][axe]:
                voisins_trouvés+=(recherche_sous_arbre(noeud[2], centre, ray_2, profondeur+1))

            return voisins_trouvés

        return recherche_sous_arbre(self.root, point, ray_2)


def load_instance(filename):
    """
    loads .pts file.
    returns distance limit and points.
    """
    with open(filename, "r") as instance_file:
        lines = iter(instance_file)
        distance = float(next(lines))
        points = [tuple(float(f) for f in line.split(",")) for line in lines]
    return distance, points


def print_components_sizes(dist_limit, points):
    """
    affichage des tailles triees de chaque composante
    """
    # on initialise notre KDTree 
    tree = KDTree(points)
    # ici on marque les points visités
    visited = set()
    # ici on marque les points non visités
    unvisited = set(points)
    # c'est là où on stockera les tailles des composantes connexes
    comp_sizes = []
    while unvisited:
        if len(visited) == len(points):
            break
        curr_point = unvisited.pop()
        visited.add(curr_point)
        comp_points = set([curr_point])
        queue = [curr_point]
        while queue:
            curr_point = queue.pop()
            voisins = KDTree.recherche_voisins(tree, curr_point, dist_limit)
            for voisin in set(voisins) - visited:
                queue.append(voisin)
                visited.add(voisin)
                comp_points.add(voisin)
            if len(visited) == len(points):
                break
        # on supprime tous les points qui appartiennent à la composante connexe trouvée du unvisited
        unvisited.difference_update(comp_points)
        comp_sizes.append(len(comp_points))
    comp_sizes.sort(reverse=True)
    print(comp_sizes)


def main():
    """
    ne pas modifier: on charge une instance et on affiche les tailles
    """
    for instance in argv[1:]:
        distance, points = load_instance(instance)        
        print_components_sizes(distance, points)
main()
