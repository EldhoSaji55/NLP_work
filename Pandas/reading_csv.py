import pandas as pd

df =pd.read_csv("data.csv", encoding="utf-8", sep=",")

c=0
if(c==1) :
    print(df)
    print(df.shape)
    print(df.columns)
    print(df.head(5))
    f=df.head(5)
    print(f.shape)
    print(df.tail(5))
else : 
    print(df.describe())






