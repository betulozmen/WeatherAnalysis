import pandas as pd
from prophet import Prophet
from prophet.plot import plot_plotly

data = pd.read_csv("data/IstanbulWeather.csv")

forecast_data = data.rename(columns = {"datetime": "ds", "temp": "y"})
print(forecast_data)


model = Prophet()
model.fit(forecast_data)
forecasts = model.make_future_dataframe(periods=30)
predictions = model.predict(forecasts)
fig = plot_plotly(model, predictions)
fig.show()
