import pandas as pd
import random

data = []

grades = ['A', 'B', 'C', 'D', 'F']

for i in range(1, 101):   # 100 rows
    weekly_self_study_hours = random.randint(1, 15)
    attendance_percentage = random.randint(40, 100)
    class_participation = random.randint(1, 10)
    total_score = random.randint(35, 95)

    # Simple logic for grade
    if total_score >= 80 and attendance_percentage >= 85:
        grade = 'A'
    elif total_score >= 65:
        grade = 'B'
    elif total_score >= 50:
        grade = 'C'
    elif total_score >= 40:
        grade = 'D'
    else:
        grade = 'F'

    data.append([
        i,
        weekly_self_study_hours,
        attendance_percentage,
        class_participation,
        total_score,
        grade
    ])

columns = [
    'student_id',
    'weekly_self_study_hours',
    'attendance_percentage',
    'class_participation',
    'total_score',
    'grade'
]

df = pd.DataFrame(data, columns=columns)

df.to_csv("student_performance.csv", index=False)

print("✅ 100 rows ka student_performance.csv successfully created")
