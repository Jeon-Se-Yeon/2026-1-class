# Write your code here.
import pandas as pd

df = pd.read_csv('./dataset/Iris.csv').iloc[:, 0:4].to_numpy()
print(df)