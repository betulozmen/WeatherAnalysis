import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv("data/IstanbulWeather.csv")

data["datetime"] = pd.to_datetime(data["datetime"], format='%Y-%m-%d')
data["year"] = data["datetime"].dt.year
data['month'] = data["datetime"].dt.month
data['day'] = data["datetime"].dt.day
print(data.head())

plt.style.use('fivethirtyeight')

plt.figure(figsize=(10, 7.5))
plt.title("Temperature Change in Istanbul Over the Years (°F)")
sns.lineplot(data=data, x='month', y='temp', hue='year')
plt.show()