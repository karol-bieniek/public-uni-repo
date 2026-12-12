import numpy as np

from typing import Callable

from NeuronLayer import NeuronLayer

from functions import FunctionAndDerivative


class NeuronNetwork():
    def __init__(self, neuron_nums: list[int], inputs_num: int, outputs_num: int,
                 activation_fad: FunctionAndDerivative, cost_fad: FunctionAndDerivative) -> None:

        self.layers: list[NeuronLayer] = []
        self._init_layers(neuron_nums, inputs_num, outputs_num, activation_fad)

        self.cost_fad: FunctionAndDerivative = cost_fad
        self.activation_fad: FunctionAndDerivative = activation_fad

    def fit(self, X: np.ndarray, y: np.ndarray, epoch_num: int, batch_size: int, gradient_algoritm: Callable,
            grad_params: dict, X_val: np.ndarray = None, y_val: np.ndarray = None) -> None:
        for _ in range(epoch_num):
            N = X.shape[0]
            indices = np.random.permutation(N)
            X_shuffled = X[indices]
            y_shuffled = y[indices]

            # ----------------------
            epoch_loss = 0.0
            correct_predictions = 0
            # ----------------------
            for start in range(0, N, batch_size):
                end = start + batch_size
                x_batch = X_shuffled[start:end]
                y_batch = y_shuffled[start:end]

                self.reset_gradient()

                for x_i, y_i in zip(x_batch, y_batch):
                    model_result = self.predict(x_i)

                    # ---------------------- # ----------------------
                    loss_vector = self.cost_fad.func(model_result, y_i)
                    epoch_loss += np.sum(loss_vector)
                    if np.argmax(model_result) == np.argmax(y_i):
                        correct_predictions += 1
                    # ---------------------- # ---------------------- # ----------------------

                    self.backpropagation(model_result, y_i)
                self.calculate_gradient_mean(batch_size)
                self.update_weights(gradient_algoritm, grad_params)

            # --- PRINTY ---
            # Średni błąd i dokładność na zbiorze treningowym
            avg_loss = epoch_loss / X.shape[0]
            accuracy = (correct_predictions / X.shape[0]) * 100

            # Obliczanie metryk na zbiorze walidacyjnym
            val_info = ""
            if X_val is not None and y_val is not None:
                val_loss = 0.0
                val_correct = 0
                for x_v, y_v in zip(X_val, y_val):
                    y_hat_v = self.predict(x_v)
                    val_loss += np.sum(self.cost_fad.func(y_hat_v, y_v))
                    if np.argmax(y_hat_v) == np.argmax(y_v):
                        val_correct += 1
                val_avg_loss = val_loss / X_val.shape[0]
                val_accuracy = (val_correct / X_val.shape[0]) * 100
                val_info = f" | Val Loss: {val_avg_loss:.6f} | Val Acc: {val_accuracy:.2f}%"

            if _ % 10 == 0 or _ == epoch_num - 1:
                print(f"Epoka {_+1:3d} | Train Loss: {avg_loss:.6f} | Train Acc: {accuracy:.2f}%{val_info}")

    def predict(self, X: np.ndarray) -> np.ndarray:
        input_size = self.layers[0].weights.shape[1]
        if len(X) != input_size:
            raise ValueError(f"Expected input vector of size {input_size}, got {X.shape[0]}")

        for layer in self.layers:
            X = layer.propagate(X)

        return X

    def update_weights(self, gradient_algoritm: Callable, grad_params: dict):
        gradient_algoritm(self.layers, grad_params)

    def reset_gradient(self) -> None:
        for layer in self.layers:
            layer.weights_gradient = np.zeros_like(layer.weights)
            layer.bias_gradient = np.zeros_like(layer.bias)

    def calculate_gradient_mean(self, batch_size: int) -> None:
        for layer in self.layers:
            layer.weights_gradient /= batch_size
            layer.bias_gradient /= batch_size

    def backpropagation(self, y_hat: np.ndarray, y: np.ndarray) -> None:
        last_layer: NeuronLayer = self.layers[-1]
        last_layer.set_errors(self.cost_fad.derivative(y_hat, y)
                              * last_layer.activation_fad.derivative(last_layer.weighted_sums))
        last_layer.update_gradient()

        for i in range(len(self.layers)-2, -1, -1):
            next_layer: NeuronLayer = self.layers[i+1]
            curr_layer: NeuronLayer = self.layers[i]

            errors = np.matmul(next_layer.weights.T, next_layer.errors) * \
                curr_layer.activation_fad.derivative(curr_layer.weighted_sums)
            curr_layer.set_errors(errors)
            curr_layer.update_gradient()

    def _init_layers(self, neuron_nums, inputs_num, outputs_num, activation_fad) -> None:
        self.layers.append(NeuronLayer(neuron_nums[0], inputs_num, activation_fad))

        for prev_layer_id, neuron_num in enumerate(neuron_nums[1:]):
            inputs_num = self.layers[prev_layer_id].neuron_num
            self.layers.append(NeuronLayer(neuron_num, inputs_num, activation_fad))

        last_inputs_num = self.layers[-1].neuron_num
        linear_fad = FunctionAndDerivative(lambda x: x, lambda x: np.ones_like(x))
        self.layers.append(NeuronLayer(outputs_num, last_inputs_num, linear_fad))
        self.layers[-1].weights = np.zeros_like(self.layers[-1].weights)
        self.layers[-1].bias = np.zeros_like(self.layers[-1].bias)
