Name,Score,Department
John,78,Cybersecurity
Mary,85,ComputerScience


import pandas as pd
data = pd.read_csv("students.csv")
print(data.head())
print(data.info())
