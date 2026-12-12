from ackley_functions import ackley_1D, ackley_1D_gradient, ackley_2D, ackley_2D_gradient
from gradients import gradient_descent_with_momentum, gradient_descent
from plotter import plot_ackey_1d_with_gradient, plot_ackey_2d_with_gradient
from matplotlib import pyplot as plt

from typing import Callable
import numpy as np
import inspect




def examine_gradient(gradient_alghorytm: Callable, points: list, optymizing_grad: Callable, optymizing_func: Callable,\
                     params_to_examine: list, params_values:dict = {}):
    has_decay = "decay_factor" in inspect.signature(gradient_alghorytm).parameters

    best_values: dict = {}
    for point in points:
        best_func_value = np.inf
        best_point = None
        best_param = None
        for param in params_to_examine:

            if has_decay:
                alg_output = gradient_alghorytm(
                                                    x0=point,
                                                    learning_rate=params_values.get('learning_rate'),
                                                    iter_num=params_values.get('iter_num', 1000),
                                                    gradient=optymizing_grad,
                                                    decay_factor = param
                                                )
            else:
                alg_output = gradient_alghorytm(
                                                    x0=point,
                                                    learning_rate=param,
                                                    iter_num=params_values.get('iter_num', 1000),
                                                    gradient=optymizing_grad
                                                )
            func_value = optymizing_func(alg_output)
            if (func_value < best_func_value):
                best_func_value = func_value
                best_point = alg_output
                best_param = param

        if not (isinstance(point, float) or isinstance(point, int)) :
            point = tuple(point)

        best_values[point] = (best_point, best_func_value, best_param)


    return best_values


def gradient_descent_experiments():
    learning_rates = [0.01, 0.05, 0.1, 0.2, 0.25, 0.3, 0.4, 0.5, 1]


    points_1d = [float(np.random.uniform(0, 30)) for _ in range(20)]
    points_1d = np.round(points_1d, 3)
    best_values_1d: dict = examine_gradient(gradient_descent, points_1d, ackley_1D_gradient, ackley_1D, learning_rates)

    for point, value in best_values_1d.items():
        x, y, lr = value
        print(f'Start w: ({point:<5.3f}). Min={y:<5.3f}, x={x:<5.3f}, z learning rate={lr}')



    points_2d = [np.array([np.random.uniform(-10, 10), np.random.uniform(-10, 10)]) for _ in range(20)]
    points_2d = np.round(points_2d, 3)
    best_values_2d = examine_gradient(gradient_descent, points_2d, ackley_2D_gradient, ackley_2D, learning_rates)

    for point, value in best_values_2d.items():
        args, val, lr = value
        x1, x2 = point
        fx1, fx2 = tuple(args)
        print(f'Start w: ({x1:<5.3f}, {x2:<5.3f}). Min={val:<5.3f}, x=({fx1:<5.3f},{fx2:<5.3f}), z learning rate={lr}')


def compare_algorytms(points: list[list], gradient: Callable, function: Callable):
    learn_rates_dec_factors = [0, 0.01, 0.05, 0.1, 0.2, 0.25, 0.3, 0.4, 0.5, 1]

    for point in points:
        key = tuple(point)
        result = examine_gradient(gradient_descent, [point], gradient, function, learn_rates_dec_factors)
        _, best_value, learning_rate = result[key]
        if isinstance(best_value, np.ndarray):
            best_value = best_value.item()
        print(f'Start w: {list(point)}. Min={best_value:<5.4f}, z learning rate={learning_rate}')

        params = {'learning_rate': learning_rate}
        result = examine_gradient(gradient_descent_with_momentum, [point], gradient, function,
                                learn_rates_dec_factors, params)
        _, best_value, decay_factor = result[key]
        if isinstance(best_value, np.ndarray):
            best_value = best_value.item()
        print(f'Start w: {list(point)}. Min={best_value:<5.4f}, z learning rate={learning_rate}, decay_factor={decay_factor}\n')


def main() -> None:

    #  # Wartości dla różnych punktów
    # gradient_descent_experiments()


     # WYKRESY
     # ACKLEY 1D
    # x_bext_normal, x_history_normal = gradient_descent(x0=27.745, learning_rate=0.1, iter_num=1000, \
    #                                                gradient=ackley_1D_gradient, return_history=True)
    # print(f'Najlepszy punkg {x_bext_normal} dla która wartość f(x) wynosi {ackley_1D(x_bext_normal)}')
    # plot_ackey_1d_with_gradient(x_history_normal, ackley_1D(x_history_normal))

    # # ACKLEY 2D
    best_point, points_hisory = gradient_descent([-2.571, -6.066], 0.1, 1000, ackley_2D_gradient, True)
    print(f'Najlepszy punkg {best_point} dla która wartość f(x1, x2) wynosi {ackley_2D(best_point)}')
    plot_ackey_2d_with_gradient(points_hisory)




    # # PORÓWANIE DLA ACKLEYA W 1D
    # points = np.random.uniform(0, 30, 20)
    # points = np.round(points, 3)
    # points = [[point] for point in points]
    # compare_algorytms(points, ackley_1D_gradient, ackley_1D)


    # # PORÓWANIE DLA ACKLEYA W 2D
    # points = [np.array([np.random.uniform(-10, 10), np.random.uniform(-10, 10)]) for _ in range(20)]
    # points = np.round(points, 3)
    # compare_algorytms(points, ackley_2D_gradient, ackley_2D)


if __name__ == "__main__":
    main()