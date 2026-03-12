import pandas as pd
import plotly.express as px

data = pd.read_csv("data/IstanbulWeather.csv")

figure = px.scatter(data_frame=data, x="humidity", y="temp", size="temp", trendline="ols", title="Relationship Between Temperature and Humidity")

figure.show()