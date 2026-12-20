# Worksheet 13B — Captioned QR Code Generator

## 1. What It Does

This Python program generates a QR code containing a GitHub repository URL and adds a caption underneath it.

## 2. Libraries Used

**qrcode:** Generates the QR code from the supplied URL.

**Pillow:** Creates the final image, places the QR code on a canvas, and draws the caption.

## 3. Prerequisites

- Python 3 installed.
- pip installed.
- Pillow.
- qrcode with Pillow support.

Install the required libraries:

```bash
python3 -m pip install -r requirements.txt
```

## 4. How to Run

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Run:

```bash
python main.py
```

## 5. Expected Output

The program generates `qr_with_caption.png`.

The image contains a scannable QR code at the top and the caption "SCAN TO VISIT MY GITHUB" underneath.

![Captioned QR code](qr_with_caption.png)

The terminal displays:

```text
Combined QR code created successfully!
```

## 6. Limitations

- The GitHub URL is currently written directly in the Python program.
- The program generates one QR code per execution.
- The caption is fixed and cannot currently be customized through command-line arguments.
- The program requires Pillow and qrcode to be installed before execution.
