import pandas as pd

data = pd.read_csv(r"C:\Users\Hamza\Downloads\Cloud_credits\Iris Flower Classification\IRIS.csv")

print(data.info())
print(data.head())
print(data.isnull().sum())

print(data["species"].value_counts())

from sklearn.model_selection import train_test_split

X = data.drop("species", axis=1)
y = data["species"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

from sklearn.tree import DecisionTreeClassifier

model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

y_pred = model.predict(X_test)

acs = accuracy_score(y_test, y_pred)
cm = confusion_matrix(y_test, y_pred)
cr = classification_report(y_test, y_pred)

print("Accuracy : \n", acs)
print("\n Confusion Matrix : \n", cm)
print("\n Classification Report : \n", cr)


from sklearn import tree
import matplotlib.pyplot as plt

plt.figure(figsize=(12,8))
tree.plot_tree(
    model,
    feature_names=X.columns,
    class_names=data["species"].unique(),
    filled=True
)
plt.show()


