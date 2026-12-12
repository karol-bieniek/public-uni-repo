from DecisionTree import DecisionTree
from solver import Solver
from typing import override

import numpy as np
import math


class RandomForest(Solver):
    def __init__(self, tree_number: int, max_depth: int, sample_percent: float):
        self.tree_number: int = tree_number
        self.forest: list[DecisionTree] = None
        self.max_depth: int = max_depth
        self.sample_percent: int = sample_percent


    @override
    def get_parameters(self) -> dict:
        return { 'tree_number': self.tree_number,
                 'max_depth': self.max_depth,
                 'sample_percent': self.sample_percent }


    def set_hiperparam(self, hiperparam_name: str, hiperparam_value) -> None:
        params = self.get_parameters()
        if hiperparam_name in params:
            setattr(self, hiperparam_name, hiperparam_value)
        else:
            raise ValueError(f"Nie ma takiego parametru!")


    @override
    def fit(self, X, y):
        self.forest = self._build_forest(X, y)


    @override
    def predict(self, X):
        predictions: list = []

        trees_predictions = np.array([tree.predict(X) for tree in self.forest])

        for col_id in range(trees_predictions.shape[1]):
            classes_per_row = trees_predictions[:, col_id]
            classified_class = np.bincount(classes_per_row).argmax()
            predictions.append(classified_class)

        return np.array(predictions)



    def _build_forest(self, data_set: np.ndarray[np.ndarray], classes: np.ndarray) -> list[DecisionTree]:
        attributes_ids: list = [attr_id for attr_id in range(data_set.shape[1])]
        samples_in_tree: int = int(data_set.shape[0] * self.sample_percent)
        attrs_num: int = math.floor(math.sqrt(len(attributes_ids)))

        trees: list[DecisionTree] = []
        for _ in range(self.tree_number):

            ids = np.random.choice(data_set.shape[0], size=samples_in_tree, replace=True)
            attributes_ids_subset = np.random.choice(attributes_ids, size=attrs_num, replace=False)

            decision_tree = DecisionTree(self.max_depth)
            decision_tree.fit(data_set[ids], classes[ids], attributes_ids_subset)

            trees.append(decision_tree)

        return trees