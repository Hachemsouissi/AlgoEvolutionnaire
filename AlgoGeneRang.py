import random
import math
import copy

def calculer_distance_totale(solution, matrice_distances):
    distance_totale = 0
    for i in range(len(solution) - 1):
        distance_totale += matrice_distances[solution[i]][solution[i + 1]]
    distance_totale += matrice_distances[solution[-1]][solution[0]]
    return distance_totale

def creer_individu(nombre_villes):
    individu = list(range(nombre_villes))
    random.shuffle(individu)
    return individu

def creer_population_initial(taille_population, nombre_villes):
    """Crée la population initiale"""
    return [creer_individu(nombre_villes) for _ in range(taille_population)]

def evaluer_population(population, matrice_distances):
    """Évalue la distance de chaque individu"""
    distances = [calculer_distance_totale(individu, matrice_distances) for individu in population]
    return distances

def selection_rang(population, distances):
    """Sélection par rang - les individus sont classés et sélectionnés selon leur rang"""
    # Trier les individus par distance (du meilleur au pire)
    population_triee = [ind for _, ind in sorted(zip(distances, population), key=lambda x: x[0])]
    # Attribuer des poids basés sur le rang (meilleur rang = meilleur poids)
    taille = len(population)
    poids = [taille - i for i in range(taille)]  # Le meilleur a le poids le plus élevé
    # Sélectionner deux parents
    parent1 = random.choices(population_triee, weights=poids)[0]
    parent2 = random.choices(population_triee, weights=poids)[0]
    return parent1, parent2

def croisement_OX(parent1, parent2):
    """Croisement par ordre (Order Crossover - OX)"""
    taille = len(parent1)
    # Choisir deux points de coupure aléatoires
    point1, point2 = sorted(random.sample(range(taille), 2))
    # Créer l'enfant avec des valeurs None
    enfant = [None] * taille
    # Copier la section entre les points de coupure du parent1 à l'enfant
    for i in range(point1, point2 + 1):
        enfant[i] = parent1[i]
    # Remplir le reste avec les éléments du parent2 dans l'ordre
    position = (point2 + 1) % taille
    for gene in parent2:
        if gene not in enfant:
            while enfant[position] is not None:
                position = (position + 1) % taille
            enfant[position] = gene
    return enfant

def mutation_echange(individu, taux_mutation):
    """Mutation par échange de deux gènes"""
    if random.random() < taux_mutation:
        i, j = random.sample(range(len(individu)), 2)
        individu[i], individu[j] = individu[j], individu[i]
    return individu


def creer_nouvelle_generation(population, distances, taux_mutation, taux_elitisme):
    """Crée une nouvelle génération"""
    nouvelle_population = []
    taille_population = len(population)
    # Élitisme - garder les meilleurs individus
    nombre_elites = int(taille_population * taux_elitisme)
    indices_tries = sorted(range(len(distances)), key=lambda i: distances[i])
    elites = [population[i] for i in indices_tries[:nombre_elites]]
    nouvelle_population.extend(elites)
    # Compléter la population avec des enfants
    while len(nouvelle_population) < taille_population:
        parent1, parent2 = selection_rang(population, distances)
        enfant = croisement_OX(parent1, parent2)
        enfant = mutation_echange(enfant, taux_mutation)
        nouvelle_population.append(enfant)
    return nouvelle_population


def algorithme_genetique_rang(matrice_distances, taille_population=100, taux_mutation=0.1,taux_elitisme=0.1, nombre_generations=500):
    """Algorithme génétique avec sélection par rang"""
    nombre_villes = len(matrice_distances)
     # Créer la population initiale
    population = creer_population_initial(taille_population, nombre_villes)
    meilleure_distance_globale = float('inf')
    meilleure_solution_globale = None
    print("Début de l'algorithme génétique (sélection par rang)...")
    for generation in range(nombre_generations):
        # Évaluation
        distances = evaluer_population(population, matrice_distances)
        # Mettre à jour la meilleure solution
        meilleure_distance_gen = min(distances)
        index_meilleur = distances.index(meilleure_distance_gen)
        meilleure_solution_gen = population[index_meilleur]
        if meilleure_distance_gen < meilleure_distance_globale:
            meilleure_distance_globale = meilleure_distance_gen
            meilleure_solution_globale = copy.deepcopy(meilleure_solution_gen)
        # Afficher les progrès
        if generation % 50 == 0:
            distance_moyenne = sum(distances) / len(distances)
            print(
                f"Génération {generation}: Meilleure = {meilleure_distance_gen:.1f}, Moyenne = {distance_moyenne:.1f}")
        # Créer nouvelle génération
        population = creer_nouvelle_generation(population, distances, taux_mutation, taux_elitisme)
    print(f"Génération {nombre_generations}: Meilleure distance = {meilleure_distance_globale}")
    return meilleure_solution_globale, meilleure_distance_globale

# Matrice des distances
matrice_distances = [
    [0, 2, 2, 7, 15, 2, 9, 7, 0, 5],
    [2, 0, 10, 4, 7, 1, 7, 15, 8, 2],
    [3, 10, 0, 1, 4, 3, 3, 4, 2, 1],
    [7, 4, 1, 0, 2, 15, 7, 7, 5, 4],
    [7, 10, 4, 2, 0, 7, 3, 2, 2, 7],
    [2, 3, 3, 7, 7, 0, 1, 7, 2, 10],
    [5, 7, 3, 7, 3, 1, 0, 2, 1, 3],
    [7, 7, 4, 7, 2, 7, 2, 0, 1, 10],
    [6, 8, 2, 5, 2, 2, 1, 1, 0, 15],
    [5, 2, 3, 4, 7, 10, 3, 10, 15, 0]
]

# Paramètres de l'algorithme génétique
taille_population = 100
taux_mutation = 0.1
taux_elitisme = 0.1
nombre_generations = 500

# Exécuter l'algorithme
meilleure_solution, meilleure_distance = algorithme_genetique_rang(
    matrice_distances=matrice_distances,
    taille_population=taille_population,
    taux_mutation=taux_mutation,
    taux_elitisme=taux_elitisme,
    nombre_generations=nombre_generations
)

print("Meilleure solution trouvée:", meilleure_solution)
print("Distance minimale:", meilleure_distance)
print("Paramètres utilisés:")
print(f"  - Taille population: {taille_population}")
print(f"  - Taux mutation: {taux_mutation}")
print(f"  - Taux élitisme: {taux_elitisme}")
print(f"  - Nombre générations: {nombre_generations}")