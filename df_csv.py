import pandas as pd

students = {
    "name": ["Ravi", "Sita", "Kiran"],
    "course": ["Python", "Java", "DevOps"],
    "marks": [80, 90, 75]
}

df = pd.DataFrame(students)

df.to_csv("students.csv", index=False)

print("CSV file created successfully")

## Reading Data From CSV File
df = pd.read_csv("students.csv")

print(df)
print(df.info())