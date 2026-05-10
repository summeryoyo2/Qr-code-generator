# QR Code Generator - URL to PNG

A simple Python script to generate high-quality QR codes from any URL or text input. The script automatically organizes generated images into a dedicated folder with timestamped filenames.

## Features
* **Auto-Sizing**: Automatically adjusts the QR code version based on data length[cite: 2].
* **High Error Correction**: Uses `ERROR_CORRECT_H` (approx. 30% recovery) to ensure scannability even if the code is partially damaged[cite: 2].
* **Auto-Organization**: Automatically creates a `qrcodes/` directory to store outputs[cite: 2].
* **Unique Filenames**: Uses timestamps (`YYYYMMDD_HHMMSS`) to prevent overwriting previous files[cite: 2].

## Prerequisites & Installation

To run this script, you need to install the `qrcode` library with PNG support (`pillow`)[cite: 2].

Run the following command in your terminal:

```bash
pip install qrcode[pil] pillow