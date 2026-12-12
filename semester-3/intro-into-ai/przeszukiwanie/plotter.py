
from matplotlib import pyplot as plt
import numpy as np

from ackley_functions import ackley_1D, ackley_1D_gradient, ackley_2D, ackley_2D_gradient


def plot_ackey_1d_with_gradient(X: np.ndarray, Y: np.ndarray) -> None:
    ackley_x = np.arange(start=-20, stop=20, step=0.01)
    plt.plot(ackley_x, ackley_1D(ackley_x), label="ackley")


    plt.plot(X, Y, label="gradient", marker='x', color='red', alpha=0.5, markersize=2, linewidth=1)
    plt.title(label="Ackley function with gradient")
    plt.grid()
    plt.legend()
    plt.show()



def plot_ackey_2d_with_gradient(points: np.ndarray) -> None:
    X1 = np.linspace(-10, 10, 500)
    X2 = np.linspace(-10, 10, 500)

    X1, X2 = np.meshgrid(X1, X2)
    ackley_values = ackley_2D([X1, X2])

    plt.figure()
    plt.contourf(X1, X2, ackley_values, levels=1000)
    plt.colorbar(label="Ackley")


    plt.plot(points[0], points[1], label='gradient', marker='x', color='red', alpha=0.3, markersize=3, linewidth=2)
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.title("Ackley function with gradient")
    plt.show()
