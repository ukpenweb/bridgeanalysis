import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# === 1. Simulate Traffic Data ===
np.random.seed(42)
times = pd.date_range(start="2025-08-01", end="2025-08-02", freq="1min")[:-1]

weights = np.random.choice([1000, 2000, 3000, 4000, 5000, 10000], size=len(times), p=[0.3, 0.2, 0.2, 0.15, 0.1, 0.05])
lanes = np.random.choice([1, 2, 3], size=len(times))

df = pd.DataFrame({'timestamp': times, 'lane': lanes, 'vehicle_weight_kg': weights})
df['stress_kN'] = df['vehicle_weight_kg'] * 9.81 / 1000
df['hour'] = df['timestamp'].dt.hour

summary = df.groupby(['hour', 'lane'])['stress_kN'].sum().unstack().fillna(0)

# === 2. Plot ===
summary.plot(kind='bar', stacked=True, figsize=(12, 6), title="Hourly Traffic Load Stress on Bridge")
plt.ylabel("Stress (kN)")
plt.tight_layout()
plt.savefig("bridge_load_plot.png")
