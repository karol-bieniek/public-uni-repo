from solver import Solver
from typing import override, Callable
from evaluation import calc_target


import numpy as np


class GeneticSolver(Solver):
    def __init__(self, population_size: int, mutation_probability: float, crossover_probability: float,\
                 t_max: int) -> None:

        self.population_size = population_size
        self.mutation_probability = mutation_probability
        self.crossover_probability = crossover_probability
        self.t_max = t_max


    def _find_best(self, population: np.ndarray, individual_scores: np.ndarray, limit: int = None) -> tuple[np.ndarray, float]:
        if limit is not None:
            ones_in_indiv: np.ndarray = np.sum(population, axis=1)
            over_limit: np.ndarray = ones_in_indiv - limit
            over_limit[over_limit < 0] = 0

            individual_scores -= (over_limit)**2 * 10

        best_id: int = np.argmax(individual_scores)
        best_indiv = population[best_id]
        best_score = individual_scores[best_id]

        return best_indiv, best_score


    def _roulette_reproduction(self, population: np.ndarray, individual_scores: np.ndarray) -> np.ndarray:
        normalized_scores: np.ndarray = individual_scores + abs(individual_scores.min()) + 1

        goal_function_sum: float = np.sum(normalized_scores)
        probabilities: np.ndarray = normalized_scores / goal_function_sum

        selected_indiv_id: np.ndarray = np.random.choice(len(population), self.population_size, p=probabilities)
        reproducted_pop = population[selected_indiv_id]

        return reproducted_pop


    def _one_point_crossover(self, population: np.ndarray) -> np.ndarray:
        crossovered_pop: list = []
        np.random.shuffle(population)

        pairs_number: int = 0
        if len(population) % 2 != 0:
            crossovered_pop.append(population[-1])
            pairs_number = (self.population_size - 1) // 2
            population = population[:-1]
        else:
            pairs_number = self.population_size // 2

        paired_population = np.reshape(population, newshape=(pairs_number, 2, len(population[0])))

        for pair in paired_population:
            father: np.ndarray = pair[0]
            mother: np.ndarray = pair[1]

            if np.random.rand() < self.crossover_probability:
                crossover_point = np.random.randint(1, len(father))
                child_1: np.ndarray = np.concatenate((father[:crossover_point], mother[crossover_point:]))
                child_2: np.ndarray = np.concatenate((mother[:crossover_point], father[crossover_point:]))

                crossovered_pop.append(child_1)
                crossovered_pop.append(child_2)
            else:
                crossovered_pop.append(father)
                crossovered_pop.append(mother)

        return np.array(crossovered_pop)


    def _mutation(self, population: np.ndarray) -> np.ndarray:
        mutation_mask = np.random.rand(*population.shape) < self.mutation_probability
        population[mutation_mask] = 1 - population[mutation_mask]
        return population


    def _crossover_and_mutation(self, population: np.ndarray) -> np.ndarray:
        crossed_pop = self._one_point_crossover(population)
        return self._mutation(crossed_pop)


    @override
    def get_parameters(self) -> tuple[int, float, float, int]:
        return self.population_size, self.mutation_probability, self.crossover_probability, self.t_max


    @override
    def solve(self, goal_function: Callable[[np.ndarray], float], indiv_size: int, limit: int = None) -> tuple[np.ndarray, float]:
        population: np.ndarray = np.random.randint(0, 2, size=(self.population_size, indiv_size))
        individual_scores: np.ndarray = goal_function(population)

        best_indiv, best_indiv_score = self._find_best(population, individual_scores, limit)

        t: int = 0
        while t < self.t_max:
            reproducted_pop = self._roulette_reproduction(population, individual_scores)
            mutants = self._crossover_and_mutation(reproducted_pop)
            mutants_scores = goal_function(mutants)

            best_mutant, best_mutant_score = self._find_best(mutants, mutants_scores, limit)
            if best_mutant_score > best_indiv_score:
                best_indiv = best_mutant
                best_indiv_score = best_mutant_score

            population = mutants
            individual_scores = mutants_scores
            t += 1

        return best_indiv, best_indiv_score
