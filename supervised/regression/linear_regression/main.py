import pandas as pd
import json

from supervised_learning.regression.linear_regression.assets import (
    hypo_func,
    calc_mean_absolute_error,
    calc_mean_squared_error,
    plot_visuals
)

# Importing Training Data
data: pd.DataFrame = pd.read_csv("data/training_data.csv")

title: str = "House Prices Prediction Based On Area"
labels: list[str] = [data.columns[0], data.columns[1]]

# Testing Data
x_tests: list[float] = pd.read_csv("data/testing_data.csv")[labels[0]].to_list()
y_predictions: list[float] = [hypo_func(data, labels, i) for i in x_tests]

testing_data: list[list[float]] = [x_tests, y_predictions]

# Evaluation
y_hypo: list[float] = [hypo_func(data, labels, i) for i in data[labels[0]]]
y_actual: list[float] = data[labels[1]].to_list()

# Outputs
prediction_data: pd.DataFrame = pd.DataFrame({
    labels[0]: x_tests,
    labels[1]: y_predictions
})

mean_absolute_error: float = calc_mean_absolute_error(y_hypo, y_actual)
mean_squared_error: float = calc_mean_squared_error(y_hypo, y_actual)

evaluation_data: dict = {
    "y_hypo": y_hypo,
    "y_actual": y_actual,
    "mean_absolute_error": mean_absolute_error,
    "mean_squared_error": mean_squared_error
}

prediction_data.to_csv("outputs/predictions.csv", index=False)

with open("outputs/evaluation.json", "w", encoding="utf-8") as file:
    json.dump(evaluation_data, file, indent=4)

plot_visuals(data, labels, title, testing_data)

# Confirmation
print("Outputs Generated Successfully!")