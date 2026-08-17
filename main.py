import pandas as pd

marks = pd.Series([80, 90, 75, 60])
print(marks)

###########################################
students = {
    "name": ["Ravi", "Sita", "Kiran"],
    "course": ["Python", "Java", "DevOps"],
    "marks": [80, 90, 75]
}

df = pd.DataFrame(students)
print(df)