import pandas as pd
import matplotlib.pyplot as plt

# ---- 1. Les CSV-filen ----
filename = "network ut og inn.csv"  # Endre til filnavnet ditt
data = pd.read_csv(filename)

# Hent kolonner
freq = data['Frequency (Hz)'].to_numpy()
trace1_amp = data['Trace 1 (dBV)'].to_numpy()
trace1_phase = data['Phase (deg)'].to_numpy()
trace2_amp = data['Trace 2 (dBV)'].to_numpy()
trace2_phase = data['Phase (deg).1'].to_numpy() if 'Phase (deg).1' in data.columns else data['Phase (deg)'].to_numpy()

# ---- 2. Filtrer frekvensområde fra 1000 Hz og oppover ----
mask = freq >= 1000
freq = freq[mask]
trace1_amp = trace1_amp[mask]
trace1_phase = trace1_phase[mask]
trace2_amp = trace2_amp[mask]
trace2_phase = trace2_phase[mask]

# ---- 3. Plot amplituderespons ----
plt.figure(figsize=(10, 4))
plt.plot(freq, trace1_amp, label="v_out")
plt.plot(freq, trace2_amp, label="v_in")
plt.xlabel("Frekvens (Hz)")
plt.ylabel("Amplitude (dBV)")
plt.title("Spektrumsanalyse")
plt.xscale('log')
plt.grid(True, which='both', ls='--')
plt.legend()
plt.tight_layout()
plt.show()

# ---- 4. Plot fase ----