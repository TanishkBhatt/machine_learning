# Linear Regression

## 1. Definition

Linear Regression is a supervised machine learning algorithm used to predict a continuous numerical value by identifying a linear relationship between input variables and output variables.

It finds the best-fitting straight line through the training data.

**Example applications:**
- Predicting house prices.
- Estimating salaries based on experience.
- Forecasting sales.
- Predicting temperature.

## 2. Mathematical Hypothesis

The hypothesis function for Simple Linear Regression is:

$$
\boxed{\hat{y}=mx+b}
$$

Where:

- $\hat{y}$ = Predicted output
- $x$ = Input feature
- $m$ = Slope (coefficient)
- $b$ = Y-intercept

The objective is to find the optimal values of $m$ and $b$.

## 3. Ordinary Least Squares (OLS)

Ordinary Least Squares is a mathematical method used to find the optimal slope and intercept by minimizing the sum of squared differences between actual and predicted values.

### Formula 1: Slope (m)

$$
\boxed{
m=\frac{\sum_{i=1}^{n}(x_i-\bar{x})(y_i-\bar{y})}
{\sum_{i=1}^{n}(x_i-\bar{x})^2}
}
$$

### Formula 2: Intercept (b)

$$
\boxed{b=\bar{y}-m\bar{x}}
$$

Where:

- $x_i$ = Individual input value
- $y_i$ = Individual actual output value
- $\bar{x}$ = Mean of all input values
- $\bar{y}$ = Mean of all actual output values
- $n$ = Number of training observations

**Important:** These formulas calculate the coefficients directly without iterative optimization.

## 4. Model Evaluation

After fitting the model, evaluate its predictions using:

### Mean Absolute Error (MAE)

$$
MAE=\frac{1}{n}\sum_{i=1}^{n}|y_i-\hat{y}_i|
$$

### Mean Squared Error (MSE)

$$
MSE=\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat{y}_i)^2
$$

These metrics measure prediction errors. MAE is not the objective minimized by standard OLS.

## 5. Training and Testing Workflow

1. Collect the dataset.
2. Extract input features ($X$) and actual outputs ($Y$).
3. Calculate the means of $X$ and $Y$.
4. Calculate the slope ($m$) using OLS.
5. Calculate the intercept ($b$).
6. Construct the hypothesis function.
7. Generate predictions.
8. Evaluate predictions using MAE and MSE.
9. Visualize the data and regression line.
10. Test the trained model on unseen data.

## 6. Key Concepts

| Concept | Purpose |
|---|---|
| Hypothesis | Predicts output values |
| OLS | Calculates optimal coefficients |
| Slope ($m$) | Represents the rate of change |
| Intercept ($b$) | Represents the predicted output when $x=0$ |
| MAE | Measures average absolute error |
| MSE | Measures average squared error |
| Training data | Used to fit the model |
| Testing data | Used to evaluate the model |

## 7. Limitations

- Assumes a linear relationship between input and output.
- Sensitive to extreme outliers.
- Simple Linear Regression uses only one input feature.
- Predictions outside the training range may be unreliable.

---

**Conclusion:** Linear Regression models the relationship between input and output variables using a straight line. Ordinary Least Squares provides a direct mathematical method to calculate the optimal slope and intercept by minimizing squared prediction errors.