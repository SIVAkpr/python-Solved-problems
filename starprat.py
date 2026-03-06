import numpy as np
import matplotlib.pyplot as plt

# Subcarriers (small example)
num_subcarriers = 16
subcarriers = np.arange(num_subcarriers)

# True channel (smooth sinusoidal-like)
true_channel = 0.8 + 0.3*np.sin(2*np.pi*subcarriers/num_subcarriers)

# Pilot positions
pilot_idx = [0, 4, 8, 12]
pilots = np.sign(np.random.randn(len(pilot_idx)))  # ±1 pilots

# Received = true*h + noise
snr_db = 15
snr_linear = 10**(snr_db/10)
noise_var = 1/snr_linear
noise = np.sqrt(noise_var/2) * np.random.randn(len(pilot_idx))
y = true_channel[pilot_idx]*pilots + noise

# LS estimate at pilots = y / pilot
h_ls_pilots = y / pilots

# Interpolation
h_ls_full = np.interp(subcarriers, pilot_idx, h_ls_pilots)

# --- Plotting ---
plt.figure(figsize=(9,5))
plt.plot(subcarriers, true_channel, label="True Channel", linewidth=2)
plt.scatter(pilot_idx, h_ls_pilots, color='red', marker='x', s=100, label="LS Estimates at Pilots")
plt.plot(subcarriers, h_ls_full, '--', label="Interpolated LS Estimate", linewidth=2)
plt.title("Simplified LS Channel Estimation Example")
plt.xlabel("Subcarrier Index")
plt.ylabel("Channel Gain")
plt.legend()
plt.grid(True)
plt.show()
