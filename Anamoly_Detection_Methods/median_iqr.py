# Anomaly Detection Using Median + IQR

import numpy as np

temps = [22, 23, 23, 24, 25, 25, 26, 26, 27, 28, 100]

Q1 = np.percentile(temps, 25)
Q3 = np.percentile(temps, 75)


anomalies = []

IQR = Q3 - Q1

lower_bound = Q1 - (1.5*IQR)
upper_bound = Q3 + (1.5*IQR)

print("Q1:", Q1)
print("Q3:", Q3)
print("Safe Lower Bound:", lower_bound)
print("Safe Upper Bound:", upper_bound)

for temp in temps:
  if temp >= lower_bound and temp <= upper_bound:
    print(f"{temp} -> Normal")
  else:
    print(f"{temp} -> Anomaly")
    anomalies.append(temp)

print("Anomalies:", anomalies)
