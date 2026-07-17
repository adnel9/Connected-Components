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


def Partition_avec_dictionnaire(pts, distance):
    """
    partitionne le plan sous forme de carrés et calcule les composantes connexes
    """
    cote, dis2 = distance/(2**0.5), distance**2
    nb_carres = int(1/cote)+1
    # initialisation du dictionnaire
    cases_points = {}
    for p_t in pts:
        key = int((p_t.coordinates[0]//cote)+nb_carres*(p_t.coordinates[1]//cote))
        try:
            cases_points[key].append(p_t)
        except KeyError:
            cases_points[key] = [p_t]
    
    # traitement des points de chaque carré
    for carre1 in cases_points:
        head = cases_points[carre1][0]
        for point in cases_points[carre1][1:]:
            head.collection.add_collection(point.collection)

    mvt = [(0, 1), (1, 1), (1, 0), (1, -1), (0, 2), (1, 2), (2, 1), (2, 0), (2, -1), (1, -2)]
    # recherche parmis les carrés voisins lesquelles entreront dans la composante connexe
    for ind_case in cases_points:
        j, i = ind_case//nb_carres, ind_case%nb_carres
        for mv in mvt:
                ind_candidat = i + mv[0] + nb_carres * (j+mv[1])
                if ind_candidat in cases_points and conn_exists(cases_points[ind_case], cases_points[ind_candidat], dis2):
                    cases_points[ind_case][0].collection.add_collection(cases_points[ind_candidat][0].collection)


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

    Partition_avec_dictionnaire(points, distance)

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
