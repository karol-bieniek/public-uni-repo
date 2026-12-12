import numpy as np
from typing import Callable


class FunctionAndDerivative:
    def __init__(self, func: Callable, derivative: Callable):
        self.func = func
        self.derivative = derivative


def mse(outputs: np.ndarray, correct_values: np.ndarray) -> float:
    return np.sum((correct_values - outputs)**2) / 2


def mse_derivative(outputs: np.ndarray, correct_values: np.ndarray) -> np.ndarray:
    return (outputs - correct_values)


def relu(x: np.ndarray) -> np.ndarray:
    return np.maximum(0, x)


def relu_derivative(x: np.ndarray) -> np.ndarray:
    gradient = np.zeros_like(x)
    gradient[x > 0] = 1.0
    return gradient


def gradient_descent_with_momentum(layers, params: dict):
    learning_rate = params.get("learning_rate")
    decay_factor = params.get("decay_factor")

    for layer in layers:
        layer.weights_momentum = decay_factor*layer.weights_momentum - learning_rate * layer.weights_gradient
        layer.bias_momentum = decay_factor * layer.bias_momentum - learning_rate * layer.bias_gradient

        layer.weights += layer.weights_momentum
        layer.bias += layer.bias_momentum


def gradient_descent(layers, params: dict):
    learning_rate = params.get("learning_rate")

    for layer in layers:
        layer.weights -= learning_rate * layer.weights_gradient
        layer.bias -= learning_rate * layer.bias_gradient
