from GeneticSolver import GeneticSolver
from evaluation import calc_target
from typing import Callable
import numpy as np



class GeneticTester:
    def __init__(self, solver: GeneticSolver, goal_function: Callable[[np.ndarray], float], indiv_size: int):
        self.solver = solver
        self.goal_function = goal_function
        self.indiv_size = indiv_size


    def random_solution_mean(self, iter_num: int) -> float:
        solutions: list = []
        for _ in range(iter_num):
            random_solution = np.random.randint(0, 2, size=self.indiv_size)
            solutions.append(self.goal_function(random_solution))

        return np.array(solutions).mean()


    def examine_solver(self, iter_num: int) -> tuple[float, float, float, float]:
        solutions: list = []

        for _ in range(iter_num):
            indiv, score = self.solver.solve(self.goal_function, self.indiv_size)
            solutions.append(score)

        solutions: np.ndarray = np.array(solutions)
        return solutions.min(), solutions.mean(), solutions.std(), solutions.max()


    def count_indiv_ones(self, iter_num: int) -> list[int]:
        ones_num: list = []
        for _ in range(iter_num):
            indiv, score = self.solver.solve(self.goal_function, self.indiv_size)
            ones_num.append(np.sum(indiv))
        return ones_num