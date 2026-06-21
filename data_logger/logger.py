import serial
import pandas as pd
from datetime import datetime
import random
import time
import os

ser = serial.Serial('COM3', 115200)

data = []
samples = 100

# baseline normal range (based on real HC-SR04 data ~17 cm)
BASE_MEAN = 17
NOISE = 0.4

try:
    for i in range(samples):

        line = ser.readline().decode(errors='ignore').strip()

        try:
            distance = float(line)

            
            # Inject hidden anomalies
            
            r = random.random()

            if r < 0.05:
                # SPIKE anomaly (sensor glitch / reflection)
                distance = random.uniform(60, 120)

            elif r < 0.07:
                # DROP anomaly
                distance = random.uniform(0, 5)

            elif r < 0.09:
                # stuck / freeze anomaly
                distance = BASE_MEAN

            # small realistic noise around baseline
            else:
                distance = distance + random.uniform(-NOISE, NOISE)

            print(distance)

            data.append([
                datetime.now(),
                distance
            ])

            time.sleep(0.1)  # small pacing

        except ValueError:
            pass

except KeyboardInterrupt:
    print("\nInterrupted manually...")

finally:
    print("\nSaving CSV...")
    
    print("Saving in:", os.getcwd())

    df = pd.DataFrame(
        data,
        columns=["Timestamp", "Distance_cm"]
    )

    df.to_csv("distance_data.csv", index=False)

    print("CSV saved!")