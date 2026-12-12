from GeneticSolver import GeneticSolver
from GeneticTester import GeneticTester
from evaluation import calc_target
from matplotlib import pyplot as plt

def algoritm_analysis() -> None:
    solver = GeneticSolver(population_size=200, mutation_probability=0.005, crossover_probability=0.85, t_max=500)
    tester = GeneticTester(solver, calc_target, 400)
    print(f'Random solution: {tester.random_solution_mean(iter_num=30):.5f}\n')

    mean_history: list = []
    std_history: list = []
    crossover_probabilities: list = [0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2, 0.1]

    for crossover_prob in crossover_probabilities:
        solver = GeneticSolver(population_size=200, mutation_probability=0.005, crossover_probability=crossover_prob, t_max=500)
        tester = GeneticTester(solver, calc_target, 400)

        min, mean, std, max = tester.examine_solver(30)

        mean_history.append(mean)
        std_history.append(std)

        print(f"Crossover probability = {crossover_prob}")
        print(f'Min: {min}')
        print(f'Mean: {mean}')
        print(f'standard deviation: {std}')
        print(f'Max: {max}')
        print("\n--------------------------------\n")

    plt.plot(crossover_probabilities, mean_history, 'o-', label='mean')
    plt.fill_between(crossover_probabilities,
                     [m - s for m, s in zip(mean_history, std_history)],
                     [m + s for m, s in zip(mean_history, std_history)],
                     color='blue', alpha=0.15, label='mean ± std')
    plt.xlabel('Crossover probability')
    plt.ylabel('Mean')
    plt.legend()
    plt.savefig('mean_history.png')
    plt.show()


def individual_analysis() -> None:
    solver = GeneticSolver(population_size=200, mutation_probability=0.005, crossover_probability=0.85, t_max=500)
    tester = GeneticTester(solver, calc_target, 400)

    ones_num: list = tester.count_indiv_ones(30)
    print(ones_num)


def main() -> None:
    algoritm_analysis()
    individual_analysis()


if __name__ == "__main__":
    main()