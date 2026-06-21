# Anomaly Detection Using Robust Z Score

import numpy as np

temps = [22, 23, 23, 24, 25, 25, 26, 26, 27, 28, 90, 100]

median = np.median(temps)

deviations = [abs(temp - median) for temp in temps]
anomalies = []

mad = np.median(deviations)

print("Median:", median)
print("MAD:", mad)

for temp in temps:
  robust_zScore = (temp - median)/mad

  if abs(robust_zScore) > 3:
    print(f"Anomaly -> {temp} with Z Score -> {robust_zScore}")
    anomalies.append(temp)
  else:
    print(f"All Ok -> {temp}")

print("Anomalies:", anomalies)