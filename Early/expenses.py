import pandas as pd 

df=pd.read_csv("expenses.csv")

df.index=["e" + str(i) for i in range (1 , len(df) +1 )]

print(df)

print(df.loc["e4"])
print(df.iloc[1: 3])

print(df[df["description"] == "Pizza"])

