# LZW Compression & Encoding Application

A modular **Lempel-Ziv-Welch (LZW)** lossless compression and encoding application written in **Python**, featuring a **Tkinter** graphical user interface (GUI) and support for multiple data modalities.

## Supported Compression Modes
- **Text & Numerical Data:** Standard LZW dictionary encoding/decoding (`src/lzw_text.py`, `src/lzw_text_metin.py`, `src/lzw_text_sayisal.py`).
- **Grayscale Images:** Direct and differential LZW image compression (`src/lzw_gray.py`, `src/lzw_gray_diff.py`).
- **RGB Color Images:** Per-channel and differential RGB LZW encoding (`src/lzw_color.py`, `src/lzw_color_diff.py`).
- **Interactive GUI:** Desktop Tkinter interface (`src/lzw_gui.py`) for selecting files, running compression/decompression, and inspecting results.

## Quick Start
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python src/lzw_gui.py
```
