import numpy as np


def ackley_1D(x: np.ndarray[float]) -> float:
    return -20*np.exp(-0.2*np.sqrt(x**2)) - np.exp(np.cos(2*np.pi*x)) + 20 + np.e


def ackley_1D_gradient(x: np.ndarray[float]) -> float:
    return 4*np.exp(-0.2*abs(x))*np.sign(x) + 2*np.pi*np.sin(2*np.pi*x)*np.exp(np.cos(2*np.pi*x))



def ackley_2D(point: np.ndarray[float]) -> float:
    x = point[0]
    y = point[1]

    return -20*np.exp(-0.2*np.sqrt((x**2 + y**2)/2)) - np.exp((np.cos(2*np.pi*x)+np.cos(2*np.pi*y))/2)+20+np.e


def ackley_2D_gradient(point: np.ndarray[float]) -> np.ndarray:
    x = point[0]
    y = point[1]

    partian_deriv_by_x = (4 * x / (np.sqrt(2) * np.sqrt(x**2 + y**2))) * np.exp(-0.2*np.sqrt((x**2+y**2)/2)) + \
                     np.pi*np.sin(2*np.pi*x) * np.exp((np.cos(2*np.pi*x)+np.cos(2*np.pi*y))/2)

    partian_deriv_by_y = (4 * y / (np.sqrt(2) * np.sqrt(x**2 + y**2))) * np.exp(-0.2*np.sqrt((x**2+y**2)/2)) + \
                        np.pi*np.sin(2*np.pi*y) * np.exp((np.cos(2*np.pi*x)+np.cos(2*np.pi*y))/2)

    return np.array([partian_deriv_by_x, partian_deriv_by_y])