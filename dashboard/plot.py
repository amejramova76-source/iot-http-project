import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../data/sensor_data.csv")

plt.figure(figsize=(10,5))
plt.plot(df["time"], df["temperature"], label="Temperature (°C)")
plt.plot(df["time"], df["humidity"], label="Humidity (%)")

plt.legend()
plt.xlabel("Time")
plt.ylabel("Value")
plt.title("IoT Sensor Data Visualization (HTTP)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

