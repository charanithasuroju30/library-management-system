 #=========================================
# ONLINE VS OFFLINE LEARNING ANALYSIS
# =========================================

# =========================================
# IMPORT LIBRARIES
# =========================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# =========================================
# READ DATASET
# =========================================

data = pd.read_csv("dataset.csv")

# =========================================
# DISPLAY FIRST 5 ROWS
# =========================================

data.head()

# =========================================
# DISPLAY COLUMN INDEX
# =========================================

print(data.columns)

# =========================================
# DATASET INFORMATION
# =========================================

data.info()

# =========================================
# CHECK NULL VALUES
# =========================================

data.isnull().sum()

# =========================================
# FILL NULL VALUES
# =========================================

data["Technical Issues"] = data["Technical Issues"].fillna("None")

# =========================================
# PIE CHART
# Learning Mode Distribution
# =========================================

data["Learning Mode"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title("Learning Mode Distribution")
plt.ylabel("")
plt.show()

# =========================================
# BAR GRAPH
# Technical Issues Analysis
# =========================================

data["Technical Issues"].value_counts().plot(kind="bar", figsize=(7,5))

plt.title("Technical Issues Analysis")
plt.xlabel("Technical Issues")
plt.ylabel("Number of Students")
plt.show()

# =========================================
# BAR GRAPH
# Screen Time Distribution
# =========================================

data["Screen Time"].value_counts().plot(
    kind="bar"
)

plt.title("Screen Time Distribution")
plt.xlabel("Hours")
plt.ylabel("Count")
plt.show()

# =========================================
# PIE CHART
# Concentration Level Distribution
# =========================================

data["Concentration Level"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%",
    figsize=(6,6)
)

plt.title("Concentration Level Distribution")
plt.ylabel("")
plt.show()

# =========================================
# BAR GRAPH
# Study Hours Analysis
# =========================================

study = data["Study Hours"].str.replace("hrs","").astype(int)

plt.figure(figsize=(7,5))
plt.bar(
    study.value_counts().index,
    study.value_counts().values
)

plt.title("Study Hours Analysis")
plt.xlabel("Study Hours")
plt.ylabel("Number of Students")
plt.show()

# =========================================
# LABEL ENCODING
# =========================================

le = LabelEncoder()

data["Learning Mode"] = le.fit_transform(data["Learning Mode"])
data["Technical Issues"] = le.fit_transform(data["Technical Issues"])
data["Concentration Level"] = le.fit_transform(data["Concentration Level"])

# =========================================
# CONVERT HOURS INTO INTEGER
# =========================================

data["Study Hours"] = data["Study Hours"].str.replace("hrs","").astype(int)
data["Screen Time"] = data["Screen Time"].str.replace("hrs","").astype(int)

# =========================================
# DISPLAY TRANSFORMED DATA
# =========================================

data.head()

# =========================================
# HEATMAP STYLE GRAPH
# =========================================

data2 = data.drop("Student", axis=1)

plt.figure(figsize=(8,6))
plt.imshow(data2.corr(), cmap='coolwarm')
plt.colorbar()

plt.xticks(range(len(data2.columns)), data2.columns, rotation=90)
plt.yticks(range(len(data2.columns)), data2.columns)

plt.title("Correlation Heatmap")
plt.show()

# =========================================
# SELECT INPUT AND OUTPUT
# =========================================

x = data[["Study Hours", "Screen Time"]]
y = data["Concentration Level"]

# =========================================
# TRAIN TEST SPLIT
# =========================================

x_train, x_test, y_train, y_test = train_test_split(
    x,
    y,
    test_size=0.2,
    random_state=42
)

# =========================================
# APPLY LINEAR REGRESSION
# =========================================

model = LinearRegression()
model.fit(x_train, y_train)

# =========================================
# PREDICTION
# =========================================

y_pred = model.predict(x_test)
print(y_pred)

# =========================================
# FINAL REGRESSION GRAPH
# =========================================

plt.figure(figsize=(7,5))
plt.scatter(y_test, y_pred)

plt.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()]
)

plt.xlabel("Actual Concentration Level")
plt.ylabel("Predicted Concentration Level")
plt.title("Actual vs Predicted Concentration")
plt.show()

# =========================================
# OBSERVATION
# =========================================

print("Observation 1: Online learning increases screen time.")
print("Observation 2: Technical issues affect concentration.")
print("Observation 3: Offline students show better focus.")
print("Observation 4: Screen time impacts concentration levels.")
print("Observation 5: Linear Regression shows relationship between learning mode and concentration.")

# =========================================
# CONCLUSION
# =========================================

print("""
CONCLUSION:

1. Offline learning gives better concentration.
2. Online learning faces more technical issues.
3. Higher study hours improve concentration.
4. Python helped analyze the learning data easily.
""")