import pandas as pd
from sklearn.tree import DecisionTreeClassifier

data = pd.read_csv("dataset.csv")

X = data.drop("disease", axis=1)
y = data["disease"]

model = DecisionTreeClassifier(criterion="entropy", max_depth=6)
model.fit(X, y)

def predict_disease(input_data):
    return model.predict([input_data])[0]