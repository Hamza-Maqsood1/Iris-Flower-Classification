🌼 Iris Flower Classification using Decision Tree
📘 Overview

This project is part of my Machine Learning & Artificial Intelligence Internship at Cloudcredits Technologies.
The goal is to classify iris flowers into three species — Setosa, Versicolor, and Virginica — based on their sepal and petal dimensions using a Decision Tree Classifier.

🎯 Objective

Build a supervised machine-learning model that predicts the species of an iris flower given four numeric features:

Sepal Length (cm)

Sepal Width (cm)

Petal Length (cm)

Petal Width (cm)

📊 Dataset

Name: Iris Dataset

Source: UCI Machine Learning Repository / Kaggle

Samples: 150 (50 from each species)

Classes: Iris-setosa, Iris-versicolor, Iris-virginica

Target Variable: species

⚙️ Workflow

1️⃣ Data Preprocessing

Checked for missing values (✅ none)

Verified class distribution (50 per class)

Split data into 80 % training and 20 % testing

2️⃣ Model Building

Used DecisionTreeClassifier from scikit-learn

Trained model on training set (fit(X_train, y_train))

3️⃣ Evaluation Metrics

Accuracy Score

Confusion Matrix

Classification Report (Precision, Recall, F1-Score)

4️⃣ Visualization

Generated a Decision Tree plot using tree.plot_tree() for interpretability.

🧾 Results
Metric	Score
Accuracy	1.00 (100 %)
Precision	1.00
Recall	1.00
F1 Score	1.00

Decision Tree perfectly classified all test samples.

💡 Insights

Petal length and petal width are the most important features for classification.

Decision Tree offers great interpretability for this small dataset.

You can experiment with Logistic Regression or Random Forest to compare results.

💾 Tech Stack

Python 3.x

pandas

matplotlib

scikit-learn
