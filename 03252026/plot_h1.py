#!/usr/bin/env python3
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime

# Read the CSV file
print("Loading data...")
data = np.genfromtxt('h1_data_wide_0325.csv', delimiter=',', skip_header=0, dtype=str)

# Extract frequency and power data
freqs = []
powers = []

for row in data:
    # Format: date, time, Hz low, Hz high, Hz step, samples, power values...
    if len(row) < 7:
        continue
    
    freq_low = float(row[2])
    freq_high = float(row[3])
    freq_step = float(row[4])
    num_samples = int(row[5])
    
    # Get power values (rest of the row)
    power_vals = [float(x) for x in row[6:] if x.strip()]
    
    # Create frequency array for this row
    freq_array = np.linspace(freq_low, freq_high, len(power_vals))
    
    freqs.extend(freq_array)
    powers.extend(power_vals)

# Convert to numpy arrays
freqs = np.array(freqs) / 1e6  # Convert to MHz
powers = np.array(powers)

print(f"Loaded {len(freqs)} data points")

# Average if we have multiple scans at same frequencies
unique_freqs = np.unique(freqs)
averaged_powers = []

for f in unique_freqs:
    mask = np.abs(freqs - f) < 0.0001  # tolerance
    averaged_powers.append(np.mean(powers[mask]))

averaged_powers = np.array(averaged_powers)

# Create the plot
plt.figure(figsize=(14, 8))

# Plot spectrum
plt.subplot(2, 1, 1)
plt.plot(unique_freqs, averaged_powers, linewidth=0.8, color='blue')
plt.axvline(x=1420.405752, color='red', linestyle='--', linewidth=2, label='H1 Rest Frequency (1420.405752 MHz)')
plt.xlabel('Frequency (MHz)', fontsize=12)
plt.ylabel('Power (dB)', fontsize=12)
plt.title('Hydrogen Line (H1) Detection - Full Spectrum', fontsize=14, fontweight='bold')
plt.grid(True, alpha=0.3)
plt.legend()

# Zoomed view around H1 line
plt.subplot(2, 1, 2)
# Zoom to ±1 MHz around H1 line
zoom_mask = (unique_freqs > 1419.4) & (unique_freqs < 1421.4)
plt.plot(unique_freqs[zoom_mask], averaged_powers[zoom_mask], linewidth=1.2, color='darkblue')
plt.axvline(x=1420.405752, color='red', linestyle='--', linewidth=2, label='H1 Rest Frequency')
plt.xlabel('Frequency (MHz)', fontsize=12)
plt.ylabel('Power (dB)', fontsize=12)
plt.title('Zoomed View Around H1 Line', fontsize=14, fontweight='bold')
plt.grid(True, alpha=0.3)
plt.legend()

plt.tight_layout()

# Save the plot
plt.savefig('h1_spectrum_plot.png', dpi=300, bbox_inches='tight')
print("✓ Spectrum saved to: h1_spectrum_plot.png")

plt.savefig('h1_spectrum_plot.pdf', bbox_inches='tight')
print("✓ Spectrum saved to: h1_spectrum_plot.pdf")

# Also show if display is available
try:
    plt.show()
except:
    print("(Display not available, but files saved)")

print(f"\nData collection complete!")
print(f"Frequency range: {unique_freqs.min():.3f} - {unique_freqs.max():.3f} MHz")
print(f"Peak power: {averaged_powers.max():.1f} dB at {unique_freqs[averaged_powers.argmax()]:.3f} MHz")

