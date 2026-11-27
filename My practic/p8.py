import pandas as pd 
import numpy as np 
import matplotlib.pyplot as pl 

marks = np.array([90,87,90,86,99])

names = ["a","b","c","d","e"]

ds = pd.DataFrame({"Names" : names, "Marks" : marks})

print("Marks")
print(ds)

print("\nAverage", np.mean(marks))
print("Max", np.max(marks))
print("Min", np.min(marks))
