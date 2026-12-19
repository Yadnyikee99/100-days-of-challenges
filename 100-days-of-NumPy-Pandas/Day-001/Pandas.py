import pandas as pd
import numpy as np


# employees = pd.DataFrame({
#     "Employee_ID": range(101, 111),
#     "Age": np.random.randint(22, 40, 10),
#     "Experience": np.random.randint(0, 15, 10),
#     "Salary": np.random.randint(25000, 100000, 10),
#     "Performance": np.random.randint(1, 6, 10)
# })

# print(employees)

# print(employees.head())
# print(employees["Salary"].mean())
# print(employees["Salary"].max())
# print(employees[employees["Salary"]>50000])
# employees["Annual_salary"] = employees["Salary"]*12
# print(employees["Experience"].mean())
# print(employees[employees["Performance"] >= 4])
# print(employees.sort_values("Salary", ascending=False))

# # Pandas

# marks = pd.Series(
#     [85, 90, 78],
#     index=["Python", "SQL", "ML"]
# )

# print(marks)
# print(marks["Python"])
# print(marks.iloc[0])

# df["Name"] # Select on column
# df[["Name", "Salary"]] #Select multiple columns
# df.iloc[0:2] # Select rows by position
# df.loc[0:2] # Select rows by label
# df[df["salary"] > 35000] # Filtering employees with salary above 35000
# df["Bonus"] = df["Salary"]* 0.10
# df["Annual_Salary"] = df["Salary"]*12
# df.sort_values("Salary", ascending=False)
# df.drop(columns=["Bonus"])
# df.rename(columns{"Name": "Employee_Name"})

import pandas as pd
import numpy as np

employees = pd.DataFrame({
    "Employee_ID": range(101, 111),

    "Name": [
        "Amit", "Priya", "Rahul", "Sneha", "Karan",
        "Neha", "Arjun", "Pooja", "Rohan", "Anjali"
    ],

    "Age": [
        25, 29, 32, 24, 38,
        27, 35, 30, 26, 33
    ],

    "Department": [
        "IT", "HR", "Finance", "IT", "Operations",
        "Finance", "IT", "HR", "Operations", "Finance"
    ],

    "Experience": [
        2, 5, 8, 1, 12,
        4, 10, 6, 3, 7
    ],

    "Salary": [
        35000, 55000, 85000, 28000, 95000,
        48000, 90000, 65000, 42000, 75000
    ],

    "Performance": [
        3, 4, 5, 2, 5,
        3, 5, 4, 3, 4
    ]
})


print(employees)

df = employees
print(df.shape)
print(df.head())
print(df.tail())
print(df[df["Salary"] > 40000])
print(df.groupby("Department")["Salary"].mean())
print()
print(df.sort_values("Age", ascending=True))

df["Experienced_Level"] = pd.cut(
    employees["Experience"],
    bins = [-1, 2, 5, 10, float("inf")],
    labels = ["Beginner", "Intermediate", "Experienced", "Expert"]
)
print(df)


