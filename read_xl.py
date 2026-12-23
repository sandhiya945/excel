import pandas as pd 
data = pd.read_excel("students.xlsx",usecols = ["name","marks"])
print(data)