#!/usr/bin/env python3
"""
compute sizes of all connected components.
sort and display.
"""
from sys import argv

class mon_Point:
    """ 
    represente un point et sa collection
    """
    def __init__(self, coordonnees):
        self.coordinates = coordonnees
        self.collection = Collection_de_point(self)


class Collection_de_point:
    """ 
    represente une collection de points
    """
    def __init__(self, racine):
        self.collection = [racine]

    def add_collection(self, nouv_collection):
        """
        fusionne 2 collections de pts
        """
        if self == nouv_collection:
            return
        for pt in nouv_collection.collection:
            self.collection.append(pt)
            pt.collection = self

    def __len__(self):
        return len(self.collection)


def load_instance(filename):
    """
    loads .pts file.
    returns distance limit and points.
    """
    with open(filename, "r") as instance_file:
        lines = iter(instance_file)
        distance = float(next(lines))
        points = [mon_Point([float(f) for f in l.split(",")]) for l in lines]
    return distance, points


def Partition_avec_matrice(points, distance):
    """
    partitionne le plan sous forme de carrés et calcule les composantes connexes
    """
    cote, dis2 = distance/(2**0.5), distance**2
    nb_carres_par_ligne = int(1/cote)+1
    # initialisation de la matrice
    carres = [[[] for _ in range(nb_carres_par_ligne)] for _ in range(nb_carres_par_ligne)]
    # insertion des points dans la mattrice
    for p_t in points:
        carres[int(p_t.coordinates[0]//cote)][int(p_t.coordinates[1]//cote)].append(p_t)
    # traitement des points de chaque carré
    for carres_x in carres:
        for carres_y in carres_x:
            for p_t in carres_y[1:]:
                carres_y[0].collection.add_collection(p_t.collection)

    mvt = [(0, 1), (1, 1), (1, 0), (1, -1), (0, 2), (1, 2), (2, 1), (2, 0), (2, -1), (1, -2)]
    # recherche parmis les carrés voisins lesquelles entreront dans la composante connexe
    for i in range(len(carres)):
        for j in range(len(carres)):
            if len(carres[i][j]) == 0:
                continue

            for mv in mvt:
                k = i + mv[0]
                l = j + mv[1]
                if k < 0 or k >= len(carres):
                    continue
                if l < 0 or l >= len(carres):
                    continue

                if conn_exists(carres[i][j], carres[k][l], dis2):
                    carres[i][j][0].collection.add_collection(carres[k][l][0].collection)


def conn_exists(carre1, carre2, dis2):
    """ vérifie si 2 carres appartiennent à la même composante """
    for pt in carre1:
        for pt2 in carre2:
            if (pt.coordinates[0]-pt2.coordinates[0])**2 + (pt.coordinates[1]-pt2.coordinates[1])**2 <= dis2:
                return True

    return False


def print_components_sizes(distance, points):
    """
    affichage des tailles triees de chaque composante
    """

    Partition_avec_matrice(points, distance)

    graphs = list(set([pt.collection for pt in points]))
    res = [len(composante) for composante in graphs]
    print(sorted(res, reverse=1))


def main():
    """
    ne pas modifier: on charge une instance et on affiche les tailles
    """
    for instance in argv[1:]:
        distance, points = load_instance(instance)
        print_components_sizes(distance, points)

main()