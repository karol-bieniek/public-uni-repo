
from typing import Callable
import numpy as np



def gradient_descent_with_momentum(x0: np.ndarray, learning_rate: float, decay_factor: float, iter_num: int,
                                   gradient: Callable, return_history: bool = False):


    x = np.array(x0, dtype=float)
    delta_x = np.zeros_like(x)

    history: list = [x.copy()]
    for _ in range(iter_num):
        delta_x = decay_factor*delta_x - learning_rate * gradient(x)
        x += delta_x

        history.append(x.copy())


    if return_history:
        return x, np.array(history).T
    else:
        return x



def gradient_descent(x0: np.ndarray, learning_rate: float, iter_num: int,
                     gradient: Callable, return_history: bool = False):

    x = np.array(x0, dtype=float)
    history: list = [x.copy()]
    for _ in range(iter_num):
        x -= learning_rate * gradient(x)
        history.append(x.copy())


    if return_history:
        return x, np.array(history).T
    else:
        return x