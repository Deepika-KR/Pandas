import pandas as pd

students = {
    "Name":["Ravi","Sita","Kiran","Rahul","Priya"],
    "Course":["Python","Java","Python","DevOps","Python"],
    "Marks":[85,90,75,60,95]
}

df = pd.DataFrame(students)
print(df[df["Course"] == "Python"])
print("---------------------------------------------")
print(df[df["Marks"] > 80])
print("--------------------------------------------")
print(df.sort_values("Marks"))
print("--------------------------------------------")
print(df['Marks'].max())
print("--------------------------------------------")
print(df['Marks'].mean())
print("--------------------------------------------")
print(df['Course'].value_counts())
print("--------------------------------------------")
def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Marks"].apply(calculate_grade)
print(df)

df.to_csv("students1.csv",index=False)
print("Student data saved to students.csv")

df_csv= pd.read_csv("students1.csv")
print("Data read from CSV:")
print(df_csv)

df.to_excel("students1.xlsx", index=False)
print("Student data saved to students.xlsx")