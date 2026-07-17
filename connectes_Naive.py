#!/usr/bin/env python3
"""
compute sizes of all connected components.
sort and display.
"""
from sys import argv
from geo.point import Point


def load_instance(filename):
    """
    loads .pts file.
    returns distance limit and points.
    """
    with open(filename, "r") as instance_file:
        lines = iter(instance_file)
        distance = float(next(lines))
        points = [Point([float(f) for f in line.split(",")]) for line in lines]

    return distance, points


def print_components_sizes(distance, points):
    """
    affichage des tailles triees de chaque composante
    """
    points_dic = {pt: set() for pt in points}
    # ici on crée un dictionnaire qui associe à chaque point ses voisins
    for pt_1 in range(len(points) - 1):
        for pt_2 in points[pt_1 + 1:]:
            if Point.distance_to(points[pt_1], pt_2) <= distance:
                points_dic[points[pt_1]].add(pt_2)
                points_dic[pt_2].add(points[pt_1])

    resultat = []
    while points_dic:
        # l'ensemble qui contiendera les points de la composante
        composante_connexe = set()
        # choix d'un point quelconque
        pt = list(points_dic.keys())[0]
        composante_connexe.add(pt)
        # recherche des points appartenant à la composante connexe
        calc_taille_composante(pt, points_dic, composante_connexe)
        resultat.append(len(composante_connexe))
    resultat.sort(reverse=True)
    print(resultat)


def calc_taille_composante(point, points_dic, composante_connexe):
    '''Calcule de la taille d'une composante connexe'''
    if point in points_dic:
        voisins_point = points_dic[point]
        composante_connexe.update(voisins_point)
        points_dic.pop(point)
        for voisin in voisins_point:
            calc_taille_composante(voisin, points_dic, composante_connexe)


def main():
    """
    ne pas modifier: on charge une instance et on affiche les tailles
    """
    for instance in argv[1:]:
        distance, points = load_instance(instance)
        print_components_sizes(distance, points)

main()

