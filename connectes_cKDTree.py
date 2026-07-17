#!/usr/bin/env python3
"""
compute sizes of all connected components.
sort and display.
"""
from sys import argv
from scipy.spatial import cKDTree
import numpy as np

def load_instance(filename):
    """
    loads .pts file.
    returns distance limit and points.
    """
    with open(filename, "r") as instance_file:
        dist_limit = float(instance_file.readline())
    points = np.loadtxt(filename, delimiter=",", skiprows=1)
    return dist_limit, points


def print_components_sizes(dist_limit, points):
    """
    affichage des tailles triees de chaque composante
    """
    tree = cKDTree(points)
    visited = set()
    unvisited = set(range(len(points)))
    comp_sizes = []
    while unvisited:
        curr_point = unvisited.pop()
        visited.add(curr_point)
        comp_points = set([curr_point])
        queue = [curr_point]
        while queue:
            curr_point = queue.pop()
            neighbors = tree.query_ball_point(points[curr_point], dist_limit)
            for neighbor in set(neighbors) - visited:
                queue.append(neighbor)
                visited.add(neighbor)
                comp_points.add(neighbor)
        unvisited.difference_update(comp_points)
        comp_sizes.append(len(comp_points))
    comp_sizes.sort(reverse=True)
    print(comp_sizes)


def main():
    """
    ne pas modifier: on charge une instance et on affiche les tailles
    """
    for instance in argv[1:]:
        dist_limit, points = load_instance(instance)
        print_components_sizes(dist_limit, points)

main()
