import pandas as pd
import matplotlib.pyplot as plt

# Hypothesis Function
def hypo_func(data: pd.DataFrame, labels: list[str], xi: float) -> float:
    x: pd.Series = data[labels[0]]
    y: pd.Series = data[labels[1]]

    x_mean: float = float(x.mean())
    y_mean: float = float(y.mean())

    try:
        slope: float = ((x - x_mean) * (y - y_mean)).sum() / ((x - x_mean) ** 2).sum()
    except ZeroDivisionError:
        raise ValueError("Cannot calculate regression: X has no variation.")
    
    intercept: float = y_mean - slope * x_mean

    return slope * xi + intercept


# Mean Absolute Error
def calc_mean_absolute_error(y_hypo: list[float], y_actual: list[float]) -> float:
    summation: float = 0
    n: int = len(y_hypo)
    for i in range(n):
        summation += abs(y_hypo[i] - y_actual[i])
        
    mean_absolute_error: float = summation/n
    return mean_absolute_error


# Mean Squared Error
def calc_mean_squared_error(y_hypo: list[float], y_actual: list[float]) -> float:
    summation: float = 0
    n: int = len(y_hypo)
    for i in range(n):
        summation += (y_hypo[i] - y_actual[i])**2
        
    mean_squared_error: float = summation/n
    return mean_squared_error


# Ploting Visuals
def plot_visuals(data: pd.DataFrame, labels: list[str], title: str, testing_data: list[list[float]]):
    plt.scatter(
        data[labels[0]], 
        data[labels[1]],
        color="green",
        label="Training Data"
    )
    plt.plot(
        data[labels[0]].to_list(),
        [hypo_func(data, labels, i) for i in data[labels[0]].to_list()],
        color="blue",
        label="Hypothesis Function"
    )
    plt.scatter(
        testing_data[0],
        testing_data[1],
        color="red",
        label="Predictions"
    )
    plt.title(title)
    plt.xlabel(labels[0])
    plt.ylabel(labels[1])
    plt.grid()
    plt.legend()
    plt.savefig("outputs/visuals.png")
