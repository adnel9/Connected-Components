#!/usr/bin/env python3
from sys import argv, exit
from random import uniform
from numpy import logspace

# les bornes de l'intervalle des n
BORNE_INF = 3.5
BORNE_SUP = 6.2

try:
	nb_divisions = int(argv[1])
except IndexError:
	print(f"Entrer le nombres de divisions de l'intervalle [10^{BORNE_INF}, 10^{BORNE_SUP}]")
	exit(1)

division_intervalle_log = logspace(BORNE_INF, BORNE_SUP, num=nb_divisions)

for n in range(nb_divisions):
	lines = []
	file = open(f"cr{n}.pts", "w")
	for i in range(int(division_intervalle_log[n])):
    		lines.append(f"{uniform(0,1)}, {uniform(0,1)}\n")
	file.writelines(lines)
