import pandas as pd
import matplotlib.pyplot as plt

# ---- 1. Les CSV-filen ----
filename = "scope ut og inn.csv"  # endre til navnet på filen din
data = pd.read_csv(filename)

# Hent kolonner
time = data['Time (s)'].to_numpy()
voltage = data['Channel 1 (V)'].to_numpy()

# ---- 2. Plot signalet ----
plt.figure(figsize=(10, 4))
plt.plot(time, voltage, label="Channel 1")
plt.xlabel("Tid (s)")
plt.ylabel("Spenning (V)")
plt.title("Hvitt støy etter båndpassfilter")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
