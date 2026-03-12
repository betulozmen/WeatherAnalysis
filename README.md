# İstanbul Hava Durumu Analizi

Bu proje, İstanbul'a ait geçmiş hava durumu verilerini Python kullanarak analiz etmektedir. Sıcaklık, nem, rüzgar hızı gibi verilerin görselleştirilmesini ve Prophet kütüphanesi ile gelecek sıcaklık tahminini içermektedir.

## Proje Yapısı

```
istanbul-hava-durumu-analizi/
├── data/
│   └── IstanbulWeather.csv
├── graphs/
│   ├── line_graph_of_mean_temp.py
│   ├── line_graph_temp_change.py
│   ├── line_graph_of_humidity.py
│   ├── line_graph_of_wind_speed.py
│   └── scatter_graph_of_humidity_and_temp.py
└── forecasting/
    └── forecastingWeather.py
```

## Görselleştirmeler

- **Ortalama Sıcaklık** – Günlük ortalama sıcaklığın zaman içindeki değişimini gösteren çizgi grafiği
- **Yıllara Göre Sıcaklık Değişimi** – Yıllara göre gruplandırılmış mevsimsel sıcaklık grafiği
- **Nem** – Günlük nem seviyesinin zaman içindeki değişimini gösteren çizgi grafiği
- **Rüzgar Hızı** – Günlük rüzgar hızının zaman içindeki değişimini gösteren çizgi grafiği
- **Sıcaklık ve Nem İlişkisi** – İki değişken arasındaki ilişkiyi gösteren dağılım grafiği 
- **Sıcaklık Tahmini** – Meta'nın Prophet kütüphanesi ile yapılan 30 günlük gelecek sıcaklık tahmini

## Kullanılan Kütüphaneler

- [Pandas](https://pandas.pydata.org/) – Veri yükleme ve işleme
- [Plotly](https://plotly.com/python/) – İnteraktif görselleştirme
- [Matplotlib](https://matplotlib.org/) – Statik grafik oluşturma
- [Seaborn](https://seaborn.pydata.org/) – İstatistiksel veri görselleştirme
- [Prophet](https://facebook.github.io/prophet/) – Zaman serisi tahmini

## Veri Kaynağı

Veriler [Visual Crossing Weather](https://www.visualcrossing.com/weather-query-builder/istanbul/?v=wizard) sitesinden alınmıştır.  
Veri seti, **1 Eylül 2024 - 1 Mart 2026** tarihleri arasındaki İstanbul'a ait günlük hava durumu kayıtlarını içermektedir.

> **Not:** Sıcaklık değerleri **Fahrenheit (°F)** cinsindendir.