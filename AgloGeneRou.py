import random
import math
import copy

def calculer_distance_totale(solution, matrice_distances):
    distance_totale = 0
    for i in range(len(solution) - 1):
        distance_totale += matrice_distances[solution[i]][solution[i + 1]]
    distance_totale += matrice_distances[solution[-1]][solution[0]]
    return distance_totale

class AlgorithmeGenetique:
    def __init__(self, matrice_distances, taille_population=100, taux_mutation=0.1,
                 taux_elitisme=0.1, nombre_generations=500):
        self.matrice_distances = matrice_distances
        self.taille_population = taille_population
        self.taux_mutation = taux_mutation
        self.taux_elitisme = taux_elitisme
        self.nombre_generations = nombre_generations
        self.nombre_villes = len(matrice_distances)

    def creer_individu(self):
        """Crée un individu (solution) aléatoire"""
        individu = list(range(self.nombre_villes))
        random.shuffle(individu)
        return individu

    def creer_population_initial(self):
        """Crée la population initiale"""
        return [self.creer_individu() for _ in range(self.taille_population)]

    def evaluer_population(self, population):
        """Évalue la fitness de chaque individu (plus la distance est petite, mieux c'est)"""
        distances = [calculer_distance_totale(individu, self.matrice_distances) for individu in population]
        # Pour la sélection par roulette, on veut que les meilleures solutions aient une plus grande probabilité
        # On inverse donc la distance (plus petite distance = plus grande fitness)
        max_distance = max(distances)
        fitness = [max_distance - distance + 1 for distance in distances]  # +1 pour éviter les valeurs nulles

        return fitness, distances

    def selection_roulette(self, population, fitness):
        """Sélection par roulette - les individus avec une meilleure fitness ont plus de chances d'être sélectionnés"""
        total_fitness = sum(fitness)
        probabilites = [f / total_fitness for f in fitness]
        # Sélectionner deux parents
        parent1 = random.choices(population, weights=probabilites)[0]
        parent2 = random.choices(population, weights=probabilites)[0]

        return parent1, parent2

    def croisement_OX(self, parent1, parent2):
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

    def mutation_echange(self, individu):
        """Mutation par échange de deux gènes"""
        if random.random() < self.taux_mutation:
            i, j = random.sample(range(len(individu)), 2)
            individu[i], individu[j] = individu[j], individu[i]
        return individu

    def creer_nouvelle_generation(self, population, fitness, distances):
        """Crée une nouvelle génération"""
        nouvelle_population = []
        # Élitisme - garder les meilleurs individus
        nombre_elites = int(self.taille_population * self.taux_elitisme)
        indices_tries = sorted(range(len(distances)), key=lambda i: distances[i])
        elites = [population[i] for i in indices_tries[:nombre_elites]]
        nouvelle_population.extend(elites)
         # Compléter la population avec des enfants
        while len(nouvelle_population) < self.taille_population:
            parent1, parent2 = self.selection_roulette(population, fitness)
            enfant = self.croisement_OX(parent1, parent2)
            enfant = self.mutation_echange(enfant)
            nouvelle_population.append(enfant)
        return nouvelle_population

    def executer(self):
        """Exécute l'algorithme génétique"""
        population = self.creer_population_initial()
        meilleure_distance_globale = float('inf')
        meilleure_solution_globale = None
        print("Début de l'algorithme génétique...")
        for generation in range(self.nombre_generations):
            # Évaluation
            fitness, distances = self.evaluer_population(population)
            # Mettre à jour la meilleure solution
            meilleure_distance_gen = min(distances)
            index_meilleur = distances.index(meilleure_distance_gen)
            meilleure_solution_gen = population[index_meilleur]
            if meilleure_distance_gen < meilleure_distance_globale:
                meilleure_distance_globale = meilleure_distance_gen
                meilleure_solution_globale = copy.deepcopy(meilleure_solution_gen)
            # Afficher les progrès
            if generation % 50 == 0:
                print(f"Génération {generation}: Meilleure distance = {meilleure_distance_gen}")
            # Créer nouvelle génération
            population = self.creer_nouvelle_generation(population, fitness, distances)
        print(f"Génération {self.nombre_generations}: Meilleure distance = {meilleure_distance_globale}")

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
ag = AlgorithmeGenetique(
    matrice_distances=matrice_distances,
    taille_population=100,
    taux_mutation=0.1,
    taux_elitisme=0.1,
    nombre_generations=500
)
meilleure_solution, meilleure_distance = ag.executer()

print("Meilleure solution trouvée:", meilleure_solution)
print("Distance minimale:", meilleure_distance)