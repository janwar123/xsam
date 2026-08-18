


















































































































import pandas as pd
import matplotlib.pyplot as plt

from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.preprocessing import LabelEncoder


# ==========================================
# 1. CREATE THE DATASET
# ==========================================

data = {
    "Outlook": [
        "Rainy", "Rainy", "Overcast", "Sunny",
        "Sunny", "Sunny", "Overcast", "Rainy",
        "Rainy", "Sunny", "Rainy", "Overcast",
        "Overcast", "Sunny"
    ],

    "Temperature": [
        "Hot", "Hot", "Hot", "Mild",
        "Cool", "Cool", "Cool", "Mild",
        "Cool", "Mild", "Mild", "Mild",
        "Hot", "Mild"
    ],

    "Humidity": [
        "High", "High", "High", "High",
        "Normal", "Normal", "Normal", "High",
        "Normal", "Normal", "Normal", "High",
        "Normal", "High"
    ],

    "Windy": [
        False, True, False, False,
        False, True, True, False,
        False, False, True, True,
        False, True
    ],

    "Play_Golf": [
        "No", "No", "Yes", "Yes",
        "Yes", "No", "Yes", "Yes",
        "Yes", "Yes", "Yes", "Yes",
        "Yes", "No"
    ]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)


# ==========================================
# 2. ENCODE CATEGORICAL DATA
# ==========================================

encoders = {}

for column in ["Outlook", "Temperature", "Humidity", "Windy"]:

    encoder = LabelEncoder()

    df[column] = encoder.fit_transform(
        df[column].astype(str)
    )

    encoders[column] = encoder


# ==========================================
# 3. SEPARATE INPUT AND OUTPUT
# ==========================================

X = df[[
    "Outlook",
    "Temperature",
    "Humidity",
    "Windy"
]]

y = df["Play_Golf"]


# ==========================================
# 4. CREATE DECISION TREE
# ==========================================

model = DecisionTreeClassifier(
    criterion="entropy",   # ID3 uses entropy
    random_state=42
)

model.fit(X, y)


# ==========================================
# 5. DISPLAY TREE USING MATPLOTLIB
# ==========================================

plt.figure(figsize=(18, 10))

plot_tree(
    model,
    feature_names=[
        "Outlook",
        "Temperature",
        "Humidity",
        "Windy"
    ],
    class_names=["No", "Yes"],
    filled=True,
    rounded=True,
    fontsize=10
)

plt.title("Decision Tree - Play Golf")

plt.show()


# ==========================================
# 6. TEST A NEW CASE
# ==========================================

new_case = {
    "Outlook": "Sunny",
    "Temperature": "Cool",
    "Humidity": "High",
    "Windy": True
}


# Encode new case
new_case_encoded = []

for column in [
    "Outlook",
    "Temperature",
    "Humidity",
    "Windy"
]:

    value = new_case[column]

    encoded_value = encoders[column].transform(
        [str(value)]
    )[0]

    new_case_encoded.append(encoded_value)


# ==========================================
# 7. MAKE PREDICTION
# ==========================================

prediction = model.predict(
    [new_case_encoded]
)


print("\n-----------------------------")
print("NEW CASE")
print("-----------------------------")

print("Outlook     :", new_case["Outlook"])
print("Temperature :", new_case["Temperature"])
print("Humidity    :", new_case["Humidity"])
print("Windy       :", new_case["Windy"])

print("\nPrediction:", prediction[0])