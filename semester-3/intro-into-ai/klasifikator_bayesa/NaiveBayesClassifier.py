import pandas as pd
import numpy as np



class NaiveBayesClassifier:
    def __init__(self):
        self.is_trained: bool = False

        self.class_probabilities: np.ndarray = None
        self.conditional_prob_words: np.ndarray = None

        self.unique_classes: np.ndarray = None


    def predict(self, X: np.ndarray) -> int:
        if not self.is_trained:
            raise AssertionError("Model is not trained")

        probs = []
        for u_class in self.unique_classes:
            prob = np.log(self.class_probabilities[u_class]) + np.sum(X * np.log(self.conditional_prob_words[u_class]))
            probs.append(prob)
        return np.argmax(np.array(probs))


    def train(self, X_train: np.ndarray, y_train: np.ndarray) -> None:
        self.unique_classes = np.unique(y_train)
        self._set_class_probabilities(y_train=y_train)
        self._set_conditional_prob(X_train=X_train, y_train=y_train)
        self.is_trained = True


    def _set_conditional_prob(self, X_train: np.ndarray, y_train: np.ndarray) -> None:

        conditional_prob_list = []
        for u_class in self.unique_classes:
            class_words: np.ndarray = X_train[y_train == u_class]
            all_class_words: int = np.sum(class_words) + X_train.shape[1]
            prob_list = []

            for word_col in class_words.T:
                prob = (np.sum(word_col)+1) / all_class_words # P(W_i | jakaś_klasa) (+1 żeby nie było 0)
                prob_list.append(prob)
            conditional_prob_list.append(prob_list)

        self.conditional_prob_words = np.array(conditional_prob_list)


    def _set_class_probabilities(self, y_train: np.ndarray) -> None:
        prob_list = []
        for u_class in self.unique_classes:
            prob = np.count_nonzero(y_train == u_class) / y_train.size
            prob_list.append(prob)

        self.class_probabilities = np.array(prob_list)
