import pandas as pd
df = pd.read_csv("weather_data.csv")
print(df["temp"].max())
r = df.dtypes
print(r)
d_dict = df.to_dict()
print(d_dict)
data_list = df["temp"].to_list()
print(data_list)
#q = df.describe()

print(df[df["temp"].max() == df.temp])
