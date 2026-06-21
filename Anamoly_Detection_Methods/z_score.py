# Anamoly Detection - Using Z score

import numpy as np

temps = [25, 26, 24, 25, 27, 25, 26, 24, 25, 21, 40]

anomalies = []

mean = np.mean(temps)
std = np.std(temps)

print("Mean:", mean)
print("Standard Deviation: ", std)

for temp in temps:
  z_score = (temp - mean)/std

  if abs(z_score) > 2:
    print(f"{temp} -> Anomaly with Z Score -> {z_score}")
    anomalies.append(z_score)
  else :
    print(f"{temp} -> Normal")

print("Anomalies:", anomalies)
