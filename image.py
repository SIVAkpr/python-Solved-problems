import numpy as np
import matplotlib.pyplot as plt

# Parameters
num_subcarriers = 64       # OFDM subcarriers
num_pilots = 16            # number of pilot symbols
snr_db = 20                # SNR in dB

# Generate true channel (random frequency response)
true_channel = (np.random.randn(num_subcarriers) + 1j*np.random.randn(num_subcarriers)) / np.sqrt(2)

# Pilot positions (evenly spaced for simplicity)
pilot_idx = np.linspace(0, num_subcarriers-1, num_pilots, dtype=int)

# Pilot symbols (BPSK: ±1)
pilots = np.random.choice([1, -1], size=num_pilots)

# Transmitted pilot matrix (diagonal)
X = np.diag(pilots)

# Noise variance
snr_linear = 10**(snr_db/10)
noise_var = 1/snr_linear

# Received pilots: y = Xh + n
h_pilot = true_channel[pilot_idx]   # channel at pilot subcarriers
noise = np.sqrt(noise_var/2) * (np.random.randn(num_pilots) + 1j*np.random.randn(num_pilots))
y = X @ h_pilot + noise

# LS estimation at pilot positions: h_hat = y / x
h_ls_pilots = y / pilots

# Interpolation (linear) to estimate full channel
h_ls_full = np.interp(np.arange(num_subcarriers), pilot_idx, h_ls_pilots.real) \
          + 1j * np.interp(np.arange(num_subcarriers), pilot_idx, h_ls_pilots.imag)

# ---- Plotting ----
plt.figure(figsize=(10,6))
plt.plot(np.abs(true_channel), label="True Channel")
plt.plot(np.abs(h_ls_full), '--', label="LS Estimated Channel")
plt.scatter(pilot_idx, np.abs(h_ls_pilots), color='red', marker='x', label="Pilot Estimates")
plt.title("Least Squares Channel Estimation in Wi-Fi (Simulation)")
plt.xlabel("Subcarrier Index")
plt.ylabel("Channel Magnitude")
plt.legend()
plt.grid(True)
plt.show()

# Plot error curve
plt.figure(figsize=(10,4))
plt.plot(np.abs(true_channel - h_ls_full), label="Estimation Error")
plt.title("Error between True and LS Estimated Channel")
plt.xlabel("Subcarrier Index")
plt.ylabel("Error Magnitude")
plt.legend()
plt.grid(True)
plt.show()
