import pandas as pd
import numpy as np

from DecisionTree import DecisionTree
from RandomForest import RandomForest
from solver import Solver

from sklearn.model_selection import train_test_split
from matplotlib import pyplot as plt


from tqdm import tqdm

# df = pd.read_csv("data/cardio_train.csv", sep=";")
# modify_data(df)


def modify_data(df: pd.DataFrame):
    df["bmi"] = df["weight"] / (df["height"]/100)**2                # height is in cm
    df = df.drop(columns=["height", "weight"])

    bmi_classes_conditions = [
        df["bmi"] < 18.5,
        (df["bmi"] >= 18.5) & (df["bmi"] < 24.9),
        (df["bmi"] >= 24.9) & (df["bmi"] < 29.9),
        (df["bmi"] >= 29.9) & (df["bmi"] < 34.9),
        df["bmi"] >= 34.9
    ]
    bmi_classes = [0, 1, 2, 3, 4]
    df["bmi"] = np.select(bmi_classes_conditions, bmi_classes).astype(int)


    blood_pressure_classes_conditions = [
        (df["ap_hi"] < 120) & (df["ap_lo"] < 80),
        (df["ap_hi"] >= 120) & (df["ap_hi"] <= 129) & (df["ap_lo"] < 80),
        ((df["ap_hi"] > 129) & (df["ap_hi"] <= 139)) | ((df["ap_lo"] >= 80) & (df["ap_lo"] <= 89)),
        (df["ap_hi"] > 139) | (df["ap_lo"] > 89),
    ]
    df = df.drop(columns=["ap_hi", "ap_lo"])
    blood_pressure_classes = [0, 1, 2, 3]
    df["blood_pressure"] = np.select(blood_pressure_classes_conditions, blood_pressure_classes)


    df["age"] = round(df["age"]/365).astype(int)
    age_classes_conditions = [
        (df['age'] < 16),
        (df['age'] >= 16) & (df['age'] <= 35),
        (df['age'] > 35) & (df['age'] <= 55),
        (df['age'] > 55)
    ]
    age_classes = [0, 1, 2, 3]
    df["age"] = np.select(age_classes_conditions, age_classes)



    order_cardio_end = ["id", "age", "gender", "bmi", "blood_pressure", "cholesterol", "gluc", "smoke", "alco", "active", "cardio"]
    df = df[order_cardio_end]


    df = df.drop(columns="id")
    df.to_csv("classified_cardio_data.csv")


def load_training_data(path_to_data: str):
    training_data = pd.read_csv(path_to_data, index_col=0)
    training_data = training_data.to_numpy(dtype=int)
    return training_data


def examine_solver(solver: Solver, training_data: np.ndarray, splited_data: tuple = None) -> tuple:

    if splited_data is None:
        X = training_data[:, :-1]
        y = training_data[:, -1]
        X_train, X_test, y_train, y_test = train_test_split(
            X, y,               # dane i etykiety
            test_size=0.2,      # 20% danych na test, 80% na trening
        )
    else:
        X_train, X_test, y_train, y_test = splited_data


    solver.fit(X_train, y_train)
    predictions: np.ndarray = solver.predict(X_test)

    true_positive = np.sum((y_test == 1) & (predictions == 1))
    true_negative = np.sum((y_test == 0) & (predictions == 0))
    false_positive = np.sum((y_test == 0) & (predictions == 1))
    false_negative = np.sum((y_test == 1) & (predictions == 0))

    accuracy = (true_positive + true_negative) / (true_negative + true_positive + false_negative + false_positive)
    precision = true_positive / (true_positive + false_positive)    # jak dobrze zgadujemy 1
    recall = true_positive / (true_positive + false_negative)       # czułość - jaki procent 1 zgadliśmy
    specificity = true_negative / (true_negative + false_positive)  # specyficzność - jak dobrze rozpoznajemy negatywne

    return accuracy, precision, recall, specificity


def collect_metrics_data(hiperparam_values: list, iter_num: int, traning_data: np.ndarray, \
                         solver: Solver, hiperparam_name: str = None) -> tuple:
    final_x_axis = []
    metrics_results = []

    for value in tqdm(hiperparam_values, desc="Value bar"):
        if isinstance(solver, DecisionTree):
            solver = DecisionTree(value)
        elif isinstance(solver, RandomForest):
            solver.set_hiperparam(hiperparam_name, value)

        final_x_axis.append(value)

        temp_metrics = []
        for _ in tqdm(range(iter_num), desc="Iteration for one value", leave=False):
            metrics = examine_solver(solver, traning_data)
            temp_metrics.append(metrics)

        metrics_results.append(np.array(temp_metrics).mean(axis=0))


    metrics_results = np.array(metrics_results).T
    final_accuracy_list, final_precision_list, final_recall_list, final_specificity = metrics_results

    return final_x_axis, final_accuracy_list, final_precision_list, final_recall_list, final_specificity


def plot_metrics(x_axis_value, accuracy, precision, recall, specificity, xlabel: str):
    plt.plot(x_axis_value, accuracy, marker='o', label='Accuracy')
    plt.plot(x_axis_value, precision, marker='s', label='Precision')
    plt.plot(x_axis_value, recall, marker='^', label='Recall')
    plt.plot(x_axis_value, specificity, marker='x', label='Specificity')

    plt.xlabel(xlabel)
    plt.ylabel("Value of metric")
    plt.title(f"Comparison of metrics for different {xlabel} value")
    plt.xticks(x_axis_value)
    plt.grid(True)
    plt.legend()
    plt.savefig("radnom_forest_max_depth.png")
    plt.show()



def compare_models(model1: Solver, model2: Solver, training_data: np.ndarray, iter_num: int) -> None:
    X = training_data[:, :-1]
    y = training_data[:, -1]

    metrics_list_model1 = []
    metrics_list_model2 = []
    for _ in tqdm(range(iter_num), desc="Compare", leave=False):
        splited_training_data = train_test_split(
            X, y,               # dane i etykiety
            test_size=0.2,      # 20% danych na test, 80% na trening
        )
        model1_metrics = examine_solver(model1, None, splited_training_data)
        model2_metrics = examine_solver(model2, None, splited_training_data)

        metrics_list_model1.append(model1_metrics)
        metrics_list_model2.append(model2_metrics)


    model1_metrics = np.array(metrics_list_model1).mean(axis=0)
    model2_metrics = np.array(metrics_list_model2).mean(axis=0)

    metrics_names = ["Accuracy", "Precision", "Recall", "Specificity"]

    print("\nModel 1:")
    for name, value in zip(metrics_names, model1_metrics):
        print(f"{name:<12}: {value:.4f}")

    print("\nModel 2:")
    for name, value in zip(metrics_names, model2_metrics):
        print(f"{name:<12}: {value:.4f}")




def main() -> None:
    training_data = load_training_data('data/classified_cardio_data.csv')
    # metrics: tuple = collect_metrics_data([2,3,4,5,6,7,8,9,10], 25, training_data, DecisionTree())
    # plot_metrics(*metrics, "Tree depth")


    # metrics: tuple = collect_metrics_data(np.arange(start=0.1, stop=1.1, step=0.1), 25, training_data, RandomForest(40, 5, 0.1), "sample_percent")
    # plot_metrics(*metrics, xlabel="Sample percent")


    # metrics: tuple = collect_metrics_data(np.arange(start=10, stop=110, step=10), 25, training_data, RandomForest(40, 5, 0.7), "tree_number")
    # plot_metrics(*metrics, xlabel="Tree Number")


    # metrics: tuple = collect_metrics_data([2,3,4,5,6,7,8,9,10], 25, training_data, RandomForest(90, 1, 0.7), "max_depth")
    # plot_metrics(*metrics, xlabel="Max Depth")

    compare_models(DecisionTree(depth=5), RandomForest(tree_number=90, max_depth=9, sample_percent=0.7), training_data, 25)


if __name__ == "__main__":
    main()