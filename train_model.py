import os
print(os.listdir())
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import pickle

# Dataset load
data = pd.read_csv("student_performance.csv")

# Grade ko label me convert karo
# A,B = Good (0) | C,D,F = Low (1)
def grade_to_label(grade):
    if grade in ['A', 'B']:
        return 0
    else:
        return 1

data['performance'] = data['grade'].apply(grade_to_label)

# Features & Target
X = data[['weekly_self_study_hours', 'attendance_percentage', 'class_participation', 'total_score']]
y = data['performance']

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LogisticRegression()
model.fit(X_train, y_train)

# Save model
pickle.dump(model, open("model.pkl", "wb"))

print("✅ Model trained successfully. model.pkl created")
