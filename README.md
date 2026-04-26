# H1 Radio Telescope with RTL-SDR

A complete, open-source workflow for hydrogen line (H1) detection using RTL-SDR hardware, Windows + WSL2, and Python plotting.

This repository collects the raw data, scripts, and instructions needed to build a low-cost, accessible radio telescope for the 1420.405752 MHz hydrogen line.

## Table of Contents

- [Project Overview](#project-overview)
- [What You Can Do](#what-you-can-do)
- [Hardware Requirements](#hardware-requirements)
- [Software Requirements](#software-requirements)
- [Quick Start](#quick-start)
- [Detailed Workflow](#detailed-workflow)
  - [1. Connect the Hardware](#1-connect-the-hardware)
  - [2. Install and Configure USBIPD](#2-install-and-configure-usbipd)
  - [3. Install RTL-SDR Tools in WSL](#3-install-rtl-sdr-tools-in-wsl)
  - [4. Collect H1 Data](#4-collect-h1-data)
  - [5. Plot the Spectrum](#5-plot-the-spectrum)
  - [6. Access and Share Results](#6-access-and-share-results)
- [Repository Contents](#repository-contents)
- [Data File Format](#data-file-format)
- [Troubleshooting](#troubleshooting)
- [Advanced Usage](#advanced-usage)
- [How to Contribute](#how-to-contribute)
- [License](#license)

## Project Overview

This project documents an end-to-end hydrogen line detection setup using an RTL-SDR receiver and a simple Python plotting pipeline.

It is designed to be:
- accessible to hobbyists and students,
- reproducible with low-cost hardware,
- compatible with Windows 10/11 using WSL2,
- documented for both beginners and advanced users.

## What You Can Do

- collect raw H1 radio telescope data around 1420 MHz,
- generate publication-quality spectrum plots,
- inspect the hydrogen line peak,
- compare quick and long integration runs,
- optionally visualize the RTL-SDR spectrum in real time with GNU Radio.

## Hardware Requirements

A basic H1 radio telescope setup should include:

- **Radio horn antenna** tuned near 1420 MHz
- **Coaxial cable** (F-type)
- **Nooelec SAWbird+ H1 filter** or equivalent 1420 MHz bandpass filter
- **NESDR SMART SDR / RTL-SDR receiver**
- **USB cable** from the RTL-SDR to your Windows PC

### Signal chain

1. Radio horn antenna
2. Coaxial cable
3. Nooelec SAWbird+ H1 filter
4. NESDR SMART SDR (RTL-SDR)
5. Computer via USB

## Software Requirements

### Windows host

- Windows 10 or 11
- WSL2 configured with Ubuntu
- `usbipd` to attach USB devices to WSL

### Ubuntu on WSL

Install the following packages:

```bash
sudo apt update
sudo apt install -y rtl-sdr librtlsdr-dev python3-numpy python3-matplotlib python3-scipy
```

> The plotting script also runs with the Python packages in this repo. If you want real-time GNU Radio support, install `gnuradio`, `qt5`, and `osmosdr` separately.

## Quick Start

```bash
# Create the repo working directory
mkdir -p /root/test_gnu
cd /root/test_gnu

# Collect a quick test dataset
rtl_power -f 1419M:1421M:2k -g 40 -i 10 -e 5m h1_data.csv

# Generate the spectrum plot
python3 plot_h1.py
```

Then open `h1_spectrum_plot.png` or `h1_spectrum_plot.pdf`.

## Detailed Workflow

### 1. Connect the Hardware

Assemble the signal chain and verify that the antenna, filter, SDR, and USB cable are connected securely.

### 2. Install and Configure USBIPD

On Windows, open PowerShell as Administrator and run:

```powershell
winget install --interactive --exact dorssel.usbipd-win
```

After installation, close and reopen PowerShell.

#### Attach the RTL-SDR device

```powershell
usbipd list
usbipd bind --busid 1-4
usbipd attach --wsl --busid 1-4
```

Replace `1-4` with the actual BUSID shown by `usbipd list`.

> Note: run `usbipd attach --wsl --busid <BUSID>` again after every restart or whenever the RTL-SDR is reconnected.

### 3. Install RTL-SDR Tools in WSL

```bash
sudo apt update
sudo apt install -y rtl-sdr librtlsdr-dev python3-numpy python3-matplotlib python3-scipy
```

Verify the device detection:

```bash
lsusb
rtl_test -t
```

Expected `lsusb` output should include a Realtek RTL2838 device.

### 4. Collect H1 Data

From `/root/test_gnu`, collect a quick test dataset:

```bash
rtl_power -f 1419M:1421M:2k -g 40 -i 10 -e 5m h1_data.csv
```

This scans from 1419 MHz to 1421 MHz with 2 kHz resolution, using 10 second integrations for 5 minutes.

#### Recommended longer integration

For stronger hydrogen-line detection, collect longer data:

```bash
rtl_power -f 1419M:1421M:2k -g 40 -i 30 -e 30m h1_data_long.csv
```

Tips:
- point the antenna toward the galactic plane,
- avoid local RFI sources like Wi-Fi and microwaves,
- observe away from the Sun if possible.

### 5. Plot the Spectrum

Run the repository plotting script:

```bash
python3 plot_h1.py
```

Outputs:
- `h1_spectrum_plot.png`
- `h1_spectrum_plot.pdf`

The script is designed for the `rtl_power` CSV format and creates both a full spectrum plot and a zoomed view around the hydrogen line at `1420.405752 MHz`.

### 6. Access and Share Results

To copy results back to Windows Desktop from WSL:

```bash
cp h1_spectrum_plot.png /mnt/c/Users/YourUsername/Desktop/
cp h1_spectrum_plot.pdf /mnt/c/Users/YourUsername/Desktop/
cp h1_data.csv /mnt/c/Users/YourUsername/Desktop/
```

You can also open the WSL folder directly from File Explorer:

```text
\\wsl$\Ubuntu\root\test_gnu\
```

## Repository Contents

- `plot_h1.py` — Python script that reads RTL-SDR CSV output and generates the H1 spectrum plot.
- `h1_data.csv` — sample raw RTL-SDR data file.
- `h1_line_detector.py` — optional GNU Radio/Qt real-time spectrum display.
- `h1_line_detector_fixed.py` — suggested fix for GNU Radio code compatibility.
- `h1_rtl_instructions (1).pdf` — original step-by-step instructions.
- `README.md` — this document.
- `LICENSE` — project license.
- `.gitignore` — ignore file patterns for Python and editor artifacts.

## Data File Format

The raw data file format produced by `rtl_power` looks like this:

```csv
2024-02-18,14:23:45,1419000000,1421000000,2000,1001,-85.2,-84.9,-85.1,...,-78.3,-85.4
```

Columns:
1. Date (`YYYY-MM-DD`)
2. Time (`HH:MM:SS`)
3. Low frequency (Hz)
4. High frequency (Hz)
5. Frequency step (Hz)
6. Number of samples
7. Power values in dB

This format is compatible with Excel, MATLAB, Python, and other analysis tools.

## Troubleshooting

### RTL-SDR Not Detected in WSL

```powershell
usbipd detach --busid 1-4
usbipd attach --wsl --busid 1-4
```

### `rtl_power` Command Not Found

```bash
sudo apt update
sudo apt install -y rtl-sdr
which rtl_power
```

### Python Module Errors

If you see `ModuleNotFoundError` for `matplotlib` or `numpy`:

```bash
sudo apt install -y python3-numpy python3-matplotlib python3-scipy
```

### No H1 Peak Visible

Possible causes:
- integration time too short,
- antenna not pointed at the sky,
- bad filter or SDR gain settings,
- local radio-frequency interference.

Try:
- longer integration (30–60 minutes),
- pointing toward the Milky Way,
- using `-g 45` or `-g 49.6` for higher gain,
- moving away from electronics.

### Plot File Not Created

Check:

```bash
ls -lh h1_data.csv
python3 plot_h1.py
pwd
ls -lh *.png
```

## Advanced Usage

### Higher Resolution Scan

```bash
rtl_power -f 1419.5M:1421.5M:500 -g 40 -i 60 -e 60m h1_hires.csv
```

### Wide Band Survey

```bash
rtl_power -f 1400M:1450M:10k -g 40 -i 10 -e 10m survey.csv
```

### Automatic Gain Mode

```bash
rtl_power -f 1419M:1421M:2k -i 30 -e 30m h1_auto.csv
```

## How to Contribute

This repository is designed for open-source collaboration.

Please contribute by:
- opening issues for hardware or software improvements,
- submitting pull requests for better plotting or analysis,
- expanding the instructions for more platforms,
- adding support for additional SDR hardware.

## License

This project is released under the MIT License. See [LICENSE](LICENSE) for details.
