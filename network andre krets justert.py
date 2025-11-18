import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ---- 1. Les CSV-filen ----
filename = "network andre krets justert.csv"  # ← bytt til riktig filnavn/sti
data = pd.read_csv(filename)

# Hent ut kolonnene fra filen
freq = data['Frequency (Hz)'].to_numpy()
amp = data['Channel 1 Magnitude (dB)'].to_numpy()

mask = (freq >= 0) & (freq <= 10000)
freq = freq[mask]
amp = amp[mask]

# ---- 2. Plot amplituderespons ----
plt.figure()
plt.plot(freq, amp, label="Amplituderespons", linewidth=1.5)
plt.xlabel("Frekvens (Hz)")
plt.ylabel("Amplitude (dB)")
plt.axvline(x=3920, color='red', linestyle='--', label="3920 Hz")  # vertikal linje
plt.title("Amplituderespons etter justering av motstand")
plt.grid(True)
plt.legend()
plt.show()

# ---- 3. Finn båndbredde ----
# Finn toppverdi og -3 dB nivå
max_amp = np.max(amp)
minus3db_level = max_amp - 3

# Finn hvor kurven krysser -3 dB-punktet
indices = np.where(np.diff(np.sign(amp - minus3db_level)) != 0)[0]

if len(indices) >= 2:
    f_low = freq[indices[0]]
    f_high = freq[indices[-1]]
    bandwidth = f_high - f_low

    print("=== Resultater ===")
    print(f"Maks amplitude: {max_amp:.2f} dB")
    print(f"-3 dB nivå: {minus3db_level:.2f} dB")
    print(f"Frekvens ved -3 dB (lav): {f_low:.2f} Hz")
    print(f"Frekvens ved -3 dB (høy): {f_high:.2f} Hz")
    print(f"Båndbredde: {bandwidth:.2f} Hz")

else:
    print("Kunne ikke finne to -3 dB krysningspunkter. Kontroller dataene.")
