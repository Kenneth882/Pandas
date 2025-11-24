import pandas as pd

df=pd.read_csv("clean.csv")
#print(df.iloc[: 5])
#print(df.isna().sum)

df["Date"]=pd.to_datetime(df["Date"])

def option(num):
    if num==1:
        cal_mean = df["Calories"].mean()
        df.fillna({"Calories": cal_mean}, inplace=True)
    if num==2:
        cal_median=df["Calories"].median()
        df["Calories"]=df["Calories"].fillna(cal_median)
    else:
        df.dropna(inplace=True)



#Part c fix any outlier above 200 mins

#takes the index using df.index and then use df.loc at that index to locate the outliers
for x in df.index:
    if df.loc[x,"Duration"]>200:
        df.loc[x,"Duration"]=120


#Some queries:
    
    #finding max value in csv:
    def max_cal(counter):
        for y in df.index:
            if df.loc[y,"Calories"]>counter:
                counter=df.loc[y,"Calories"]
        return counter
    print (max_cal(0))
    
    #or do a simple df["calories"].max()