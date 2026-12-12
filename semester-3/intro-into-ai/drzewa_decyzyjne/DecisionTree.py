from solver import Solver
from typing import override

import numpy as np


class DecisionTree(Solver):
    def __init__(self, depth: int = np.inf):
        self.tree: dict = None
        self.depth: int = depth


    @override
    def get_parameters(self) -> dict[str, int]:
        params: dict[str, int] = {
            "depth": self.depth
        }
        return params


    @override
    def fit(self, X :np.ndarray, y :np.ndarray, available_attributes_ids: list = None) -> None:
        if available_attributes_ids is None:
            available_attributes_ids = [attr_id for attr_id in range(X.shape[1])]

        self.tree = self._id3_algorytm(X, y, available_attributes_ids, self.depth)


    @override
    def predict(self, X:np.ndarray[np.ndarray]) -> np.ndarray:
        if self.tree is None:
            raise ValueError("Model must be trained first!")

        predictions: list[int] = []

        for row in X:
            node = self.tree
            while isinstance(node, dict):
                attr_id = node["attribute_id"]
                value = row[attr_id]

                if value not in node['branches']:
                    classes = np.array(self._get_leaf_classes(node))
                    best_fitting_class = np.bincount(classes).argmax()
                    predictions.append(best_fitting_class)
                    break

                node = node["branches"][value]

            if not isinstance(node, dict):
                predictions.append(node)

        return np.array(predictions)


    def _get_leaf_classes(self, node: dict, classes: list = None) -> list:
        if classes is None:
            classes = []

        for value in node['branches'].values():
            if isinstance(value, dict):
                self._get_leaf_classes(value, classes)
            else:
                classes.append(value)

        return classes


    def _id3_algorytm(self, data_set: np.ndarray[np.ndarray], classes: np.ndarray, \
                      available_attributes_ids: list, depth: int) -> dict:
        if np.unique(classes).size == 1:
            return np.unique(classes)[0]

        if len(available_attributes_ids) == 0 or depth == 0:
            return np.bincount(classes).argmax()

        best_attr_id: int = None
        max_inf_gain = -np.inf
        for attr_id in available_attributes_ids:
            inf_gain = self._inf_gain(attr_id, data_set, classes)
            if inf_gain > max_inf_gain:
                best_attr_id = attr_id
                max_inf_gain = inf_gain


        node: dict = {"attribute_id": best_attr_id, "branches": {}}


        for attr_value in np.unique(data_set[:, best_attr_id]):
            mask: np.ndarray = data_set[:, best_attr_id] == attr_value

            data_subset = data_set[mask]
            subset_classes = classes[mask]

            attr_subset = [attr_id for attr_id in available_attributes_ids if attr_id != best_attr_id]

            node["branches"][attr_value] = self._id3_algorytm(data_subset, subset_classes, attr_subset, depth-1)

        return node

    def _inf_gain(self, attribute_id: int, data_set: np.ndarray, classes: np.ndarray) -> float:
        inf: float = 0

        for attr_value in np.unique(data_set[:, attribute_id]):
            subset_classes = classes[data_set[:, attribute_id] == attr_value]
            inf += subset_classes.size / classes.size * self._enthropy(subset_classes)

        return self._enthropy(classes) - inf


    def _enthropy(self, classes: np.ndarray) -> float:
        _, classes_count = np.unique(classes, return_counts=True)
        classes_probs: np.ndarray = classes_count / classes_count.sum()
        return -np.sum(classes_probs * np.log(classes_probs))
