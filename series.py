import pandas as pd

## Create Series with Custom Index

# Create series with custom index

courses = pd.Series(
    ["Python", "JAVA", "DevOps"],
    index = ["C1", "C2", "C3"]
)

print(courses)
print(courses["C1"])






