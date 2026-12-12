import numpy as np
from functions import FunctionAndDerivative


class NeuronLayer():
    def __init__(self, neuron_number: int, inputs_num: int, activation_fad: FunctionAndDerivative) -> None:
        self.activation_fad: FunctionAndDerivative = activation_fad
        self.neuron_num: int = neuron_number

        self.weights: np.ndarray = None
        self.bias: np.ndarray = None
        self._init_weightes_biases(inputs_num)

        self.weighted_sums: np.ndarray = None
        self.errors: np.ndarray = None
        self.last_inputs: np.ndarray = None

        self.weights_gradient: np.ndarray = np.zeros_like(self.weights)
        self.bias_gradient: np.ndarray = np.zeros_like(self.bias)

        self.weights_momentum: np.ndarray = np.zeros_like(self.weights)
        self.bias_momentum: np.ndarray = np.zeros_like(self.bias)

    def propagate(self, inputs: np.ndarray) -> np.ndarray:
        self.last_inputs = inputs
        outputs: np.ndarray = np.matmul(self.weights, inputs)
        outputs += self.bias

        self.weighted_sums = outputs
        return self.activation_fad.func(outputs)

    def _init_weightes_biases(self, inputs_num) -> None:
        limit = 1 / np.sqrt(inputs_num)
        self.weights = np.random.uniform(low=-limit, high=limit,
                                         size=[self.neuron_num, inputs_num])
        self.bias = np.random.uniform(low=-limit, high=limit, size=[self.neuron_num])

    def set_errors(self, new_errors: np.ndarray) -> None:
        self.errors = new_errors

    def update_gradient(self) -> None:
        self.weights_gradient += np.outer(self.errors, self.last_inputs)  # ??? matmul (self.errors, inputs.T)
        self.bias_gradient += self.errors
