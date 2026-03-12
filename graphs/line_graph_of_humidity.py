import pandas as pd
import plotly.express as px

data = pd.read_csv("data/IstanbulWeather.csv")

figure = px.line(data, x="datetime", y="humidity", title="Humidity in Istanbul Over the Years")

figure.show()