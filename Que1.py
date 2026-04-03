# Q1: Create a dataframe for students information (name, age, percentage)
#     and calculate mean, median and mode.

import pandas as pd

data = {
    "Name": ["A", "B", "C", "D"],
    "Age": [20, 21, 19, 22],
    "Percentage": [85, 90, 88, 92]
}

df = pd.DataFrame(data)

print(df)

print("Mean:\n", df.mean(numeric_only=True))
print("Median:\n", df.median(numeric_only=True))
print("Mode:\n", df.mode(numeric_only=True))