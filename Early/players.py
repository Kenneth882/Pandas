import pandas as pd

df=pd.read_json("players.json")

print(df.head(10))
