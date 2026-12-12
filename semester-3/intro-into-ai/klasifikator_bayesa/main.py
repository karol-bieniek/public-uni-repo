import pandas as pd
import numpy as np
import re
from tqdm import tqdm
from sklearn.model_selection import train_test_split

from NaiveBayesClassifier import NaiveBayesClassifier


def encode_data(data: pd.DataFrame):
    data['v1'] = data['v1'].map({'ham': 0, 'spam': 1})
    text = " ".join(data['v2'])
    cleared_text = re.sub(r"[^\w\s]",'',text).lower()

    words_counter: dict = {}
    words_to_idx: dict = {}

    for word in cleared_text.split():
         words_counter[word] =  words_counter.get(word, 0) + 1
         if word not in words_to_idx:
            index = len(words_to_idx)
            words_to_idx[word] = index


    tokenized_data = []
    for sentence in data['v2']:
        row = np.zeros(len(words_to_idx), dtype=int)
        sentence = re.sub(r"[^\w\s]",'',sentence).lower()
        for word in sentence.split():
            idx = words_to_idx.get(word)
            row[idx] += 1
        tokenized_data.append(row)

    data['v2'] = tokenized_data

    encoded_data_df = pd.DataFrame(data['v2'].to_list()).add_prefix("w")
    final_df = pd.concat([data[['v1']], encoded_data_df], axis=1)

    final_df.to_csv("data_encoded.csv", index=False)


def examine_model(runs: int, X: np.ndarray, y: np.ndarray) -> dict:
    bayes = NaiveBayesClassifier()

    accuracies = []
    precisions = []
    recalls = []
    f1_scores = []
    specificities = []

    for _ in tqdm(range(runs)):
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

        bayes.train(X_train, y_train)

        y_pred = np.array([bayes.predict(x_t) for x_t in X_test])

        tp = np.sum((y_pred == 1) & (y_test == 1)) # spam
        tn = np.sum((y_pred == 0) & (y_test == 0))
        fp = np.sum((y_pred == 1) & (y_test == 0))
        fn = np.sum((y_pred == 0) & (y_test == 1))

        accuracy = (tp + tn) / (tp + tn + fp + fn)
        precision = tp / (tp + fp) if (tp + fp) > 0 else 0  # wśród wszystkiego jako spam ile faktycznie było spamem
        recall = tp / (tp + fn) if (tp + fn) > 0 else 0     # jaki procest spamów wykrył
        f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0
        specificity = tn / (tn + fp) if (tn + fp) > 0 else 0

        accuracies.append(accuracy)
        precisions.append(precision)
        recalls.append(recall)
        f1_scores.append(f1)
        specificities.append(specificity)

    return {
        "accuracy": np.mean(accuracies),
        "precision": np.mean(precisions),
        "recall": np.mean(recalls),
        "f1_score": np.mean(f1_scores),
        "specificity": np.mean(specificities)
    }



def main() -> None:
    df = pd.read_csv("spam.csv", usecols=["v1", "v2"], encoding='latin-1')
    encode_data(df)


    df = pd.read_csv('data_encoded.csv')
    df = df.to_numpy()
    y = df[:, 0]
    X = df[:, 1:]

    metrics = examine_model(100, X, y)
    for key, value in metrics.items():
        print(f'{key}: {value:.2f}')




if __name__ == "__main__":
    main()
