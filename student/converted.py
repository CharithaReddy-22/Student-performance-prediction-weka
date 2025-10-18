import pandas as pd 
df = pd.read_csv('student-mat.csv', sep=';')
df.to_csv('student-mat-comma.csv', index=False)
print(df.head())