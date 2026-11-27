# Aim: Python program using NumPy, Pandas and Matplotlib to analyze
# student marks and visualize academic performance

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Creating data using NumPy
marks = np.array([78, 85, 92, 67, 74])
names = ["Amit", "Sneha", "Raj", "Priya", "Karan"]

# Creating a DataFrame using Pandas
df = pd.DataFrame({"Name": names, "Marks": marks})
print("Student Data:")
print(df)

# Analysis using NumPy
print("\nAverage Marks:", np.mean(marks))
print("Highest Marks:", np.max(marks))
print("Lowest Marks:", np.min(marks))

# Visualization using Matplotlib
plt.bar(df["Name"], df["Marks"], color="skyblue")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Student Marks Analysis")
plt.show()
