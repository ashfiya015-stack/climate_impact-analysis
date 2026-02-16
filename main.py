import pandas as pd
import matplotlib.pyplot as plt 

#Load dataset
data = pd.read_csv("data.csv")
#Remove extra spaces from column names
data.columns=data.columns.str.strip().str.lower()
print(data.columns)

print("Average Rainfall:",
data["rainfall"].mean())
print("Maximum AQI:",
data["aqi"].max())
print("Minimum AQI:",
data["aqi"].min())

#Plot Rainfall Trend
plt.plot(data["year"],
data["rainfall"])
plt.title("Rainfall Trend Over Years")
plt.xlabel("Year")
plt.ylabel("Rainfall")
plt.show()
#Plot AQI Trend
plt.plot(data["year"],data["aqi"])
plt.title("AQI Trend Over Years")
plt.xlabel("Year")
plt.ylabel("AQI")
plt.show()

print("\nCorrelation between Rainfall and AQI:")
correlation = data["rainfall"].corr(data["aqi"])
print(correlation)

plt.scatter(data["rainfall"],
            data["aqi"])
plt.title("Rainfall vs AQI Relationship")
plt.xlabel("Rainfall")
plt.ylabel("AQI")
plt.show()

print("\nYear with Highest AQI:")
print(data.loc[data["aqi"].idxmax()])

print("\nYear with Lowest AQI:")
print(data.loc[data["aqi"].idxmin()])

if correlation < 0:
    print("Rainfall and AQI have a negative relationship.")
elif correlation > 0:
    print("Rainfall and AQI have a positive relationship.")
else:
    print("No relationship detected.")
    
import numpy as np

# Fit line
m, b = np.polyfit(data["rainfall"], data["aqi"], 1)

# Plot scatter
plt.scatter(data["rainfall"], data["aqi"])

# Plot regression line
plt.plot(data["rainfall"], m*data["rainfall"] + b)


plt.title("Rainfall vs AQI with Regression Line")
plt.xlabel("Rainfall")
plt.ylabel("AQI")
plt.show()
print("Missing values:")
print(data.insull().sum())
data = data.dropna()

future_rainfall = 1050
predicted_aqi = m*future_rainfall+b
print("Predicted AQI for rainfall 1050:",predicted_aqi)

