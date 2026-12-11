# Machine Learning

## 1. What is Machine Learning?

**Machine Learning (ML)** is a branch of Artificial Intelligence (AI) that enables computers to learn patterns from data and make predictions or decisions without being explicitly programmed for every individual task.

Instead of manually defining every rule, we train a machine learning model using data so that it can identify patterns and use them to make predictions or decisions on new inputs.

## 2. Examples and Applications

Machine Learning is used in several real-world applications:

- **Recommendation Systems:** Suggesting movies, music, and products based on user preferences.
- **Healthcare:** Helping analyse medical data and identify potential diseases.
- **Finance:** Detecting suspicious transactions and analysing financial patterns.
- **Image Recognition:** Identifying objects, faces, and handwritten characters.
- **Natural Language Processing:** Spam detection, language translation, and chatbots.
- **Predictive Analytics:** Predicting house prices, sales, demand, and trends.
- **Autonomous Systems:** Helping robots and other systems make decisions based on their environment.

## 3. Types of Machine Learning

Machine Learning is broadly divided into three major learning paradigms:

1. **Supervised Learning**
2. **Unsupervised Learning**
3. **Reinforcement Learning**

### 3.1 Supervised Learning

Supervised Learning is a type of machine learning in which a model is trained using **labelled data**.

Labelled data contains both:
- **Input features (X):** Information provided to the model.
- **Target labels (Y):** The actual expected outputs.

The model learns the relationship between inputs and outputs so that it can predict outputs for new, unseen inputs.

Supervised Learning has two major categories:

#### A. Classification

Classification is used when the target output belongs to a **discrete category or class**.

The model learns to assign inputs to predefined classes.

**Examples:**
- Email classification: Spam or Not Spam.
- Image classification: Cat, Dog, or Bird.
- Customer classification: High Risk or Low Risk.
- Sentiment analysis: Positive, Negative, or Neutral.

#### B. Regression

Regression is used when the target output is a **continuous numerical value**.

The model learns the relationship between input features and numerical outputs to make predictions.

**Examples:**
- Predicting house prices.
- Predicting temperature.
- Estimating product sales.
- Predicting an individual's travel time.

### 3.2 Unsupervised Learning

Unsupervised Learning is a type of machine learning in which a model is trained using **unlabelled data**.

Unlike supervised learning, the dataset does not contain predefined target outputs. Instead, the model attempts to discover hidden patterns, structures, or relationships within the data.

Two important categories are:

#### A. Clustering

Clustering is the process of grouping similar data points together based on their characteristics.

**Examples:**
- Grouping customers based on purchasing behaviour.
- Grouping news articles by topic.
- Grouping products based on similarities.
- Segmenting users based on activity patterns.

#### B. Association

Association learning identifies relationships and frequently occurring patterns between different items in a dataset.

It is commonly used in market basket analysis.

**Examples:**
- Identifying products frequently purchased together.
- Discovering relationships between customer preferences.
- Finding common combinations of items in shopping transactions.

### 3.3 Reinforcement Learning

Reinforcement Learning is a learning paradigm in which an **agent learns by interacting with an environment**.

The agent performs actions and receives rewards or penalties based on those actions. Its objective is to learn a strategy, called a policy, that maximises the cumulative reward over time.

**Important components:**
- **Agent:** The learner or decision-maker.
- **Environment:** The world in which the agent operates.
- **Action:** A decision taken by the agent.
- **Reward:** Feedback received after an action.
- **Policy:** The strategy used to select actions.

**Examples:**
- Training an AI to play games.
- Robot navigation.
- Traffic signal optimisation.
- Resource allocation.

---

## 4. Summary

| Learning Paradigm | Training Data | Main Categories |
|---|---|---|
| Supervised Learning | Labelled | Classification, Regression |
| Unsupervised Learning | Unlabelled | Clustering, Association |
| Reinforcement Learning | Interaction and reward feedback | Reward-based decision-making |

**Core Idea:** Machine Learning enables computers to learn from data and experience, identify patterns, and make predictions or decisions.