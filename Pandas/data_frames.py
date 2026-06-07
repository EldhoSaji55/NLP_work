import pandas as pd

data = {
    "Name":["John" , "Mary" , "Esio"],
    "Age" :["93","87", "25"],
    "City":["Berlin","Trier","Hamburg"]
}
df = pd.DataFrame(data)
print(df)
c =df.iloc[0]
print(c)
r=df[["Name","City"]]
print(r)