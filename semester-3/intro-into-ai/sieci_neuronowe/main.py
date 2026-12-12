from NeuronNetwork import NeuronNetwork


from functions import FunctionAndDerivative
from functions import mse, mse_derivative
from functions import relu, relu_derivative
from functions import gradient_descent_with_momentum
# from functions import gradient_descent

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split

# WCZYTANEI DANYCH
training_data = pd.read_csv('data.csv', index_col=0)
training_data = training_data.to_numpy()

# PRZYGOTOWANIE DANYC HTRENINGOWYCH
X = training_data[:, :-1]
y = training_data[:, -1]

# print(np.unique(y))
# print(len(X))

# Najpierw dzielimy na train (60%) i temp (40%)
X_train, X_temp, y_train, y_temp = train_test_split(
    X, y,
    test_size=0.4,      # 40% danych na walidację i test
    random_state=42
)

# Potem dzielimy temp na validation (20%) i test (20%)
X_val, X_test, y_val, y_test = train_test_split(
    X_temp, y_temp,
    test_size=0.5,      # połowa z 40% = 20% całości
    random_state=42
)


# KODOWANIE WYJŚĆ
num_classes = len(np.unique(y))  # automatycznie wykrywa liczbę klas
y_train = np.eye(num_classes)[y_train.astype(int)]
y_val = np.eye(num_classes)[y_val.astype(int)]
y_test = np.eye(num_classes)[y_test.astype(int)]


# INICJACJA FUNKCJI AKTYWACJI I STRATY
relu_fad = FunctionAndDerivative(relu, relu_derivative)
mse_fad = FunctionAndDerivative(mse, mse_derivative)


# INICJACJA SIECI I PARAMETÓW GRADIENTU
neuron_network = NeuronNetwork(neuron_nums=[8, 8, 8], inputs_num=10, outputs_num=6,
                               activation_fad=relu_fad, cost_fad=mse_fad)

params = {
    "learning_rate": 0.01,
    "decay_factor": 0.8
}


# TRENING
neuron_network.fit(X_train, y_train, 50, 20, gradient_descent_with_momentum, params, X_val, y_val)

# DOKŁADNOŚĆ
correct = 0
all = 0
for (x, y) in zip(X_test, y_test):
    y_hat = neuron_network.predict(x)
    if (np.argmax(y_hat) == np.argmax(y)):
        correct += 1
    all += 1

print("===================================")
print(f'TEST ACCURACY: {correct/all*100:.2f}%')
