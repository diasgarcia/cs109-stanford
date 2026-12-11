import pandas as pd

dataframe = pd.read_csv("filename.csv")

print(dataframe.head())
print(dataframe.tail())
print(dataframe.columns)

# select a column
print(dataframe["name"])

# select a row by index
i = 0
print(dataframe.iloc[i])

# select multiple rows by slice
j = 2
print(dataframe[i:j])

# select rows matching a label
print(dataframe.loc[i])

# select specific columns for all rows
print(dataframe.loc[:, ["name", "age"]])

# select rows where a column meets a condition
print(dataframe.loc[dataframe["age"] > 26])

# convert dataframe to numpy array
data = dataframe.to_numpy()
print(data)
