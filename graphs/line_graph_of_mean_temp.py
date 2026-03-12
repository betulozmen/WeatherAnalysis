import pandas as pd 
import plotly.express as px
import plotly.offline as po

data = pd.read_csv("data/IstanbulWeather.csv")

figure = px.line(data, x= "datetime", y = "temp", title="Mean Temperature in Istanbul Over the Years (°F)")

# po.plot(figure, filename='mean_temp_ist.html') # --> Eğer grafiği kaydetmek istersek!
figure.show()