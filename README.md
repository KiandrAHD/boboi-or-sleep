# 💤 BoBoi-or-Sleep

<div align="center">

```
  ____        ____        _                 ____  _                 
 | __ )  ___ | __ )  ___ (_)     ___  _ __ / ___|| | ___  ___ _ __  
 |  _ \ / _ \|  _ \ / _ \| |____/ _ \| '__|\___ \| |/ _ \/ _ \ '_ \ 
 | |_) | (_) | |_) | (_) | |___| (_) | |    ___) | |  __/  __/ |_) |
 |____/ \___/|____/ \___/|_|    \___/|_|   |____/|_|\___|\___| .__/ 
                                                             |_|    
```

**⚡ Modern Terminal UI (TUI) for Balancing Developer Productivity & Restful Sleep 😴**

[![Python Version](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Rich](https://img.shields.io/badge/UI-Rich_Terminal-magenta?style=for-the-badge&logo=gnometerminal&logoColor=white)](https://github.com/Textualize/rich)
[![Architecture](https://img.shields.io/badge/Architecture-Modular_Clean-green?style=for-the-badge)](https://github.com/KiandrAHD/boboi-or-sleep)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20|%20macOS%20|%20Linux-lightgrey?style=for-the-badge)](https://github.com/KiandrAHD/boboi-or-sleep)

</div>

---

## 🌐 Language / Bahasa
- [🇬🇧 English](#-english)
- [🇮🇩 Bahasa Indonesia](#-bahasa-indonesia)

---

# 🇬🇧 English

## 📖 Overview

**BoBoi-or-Sleep** is a modern Terminal User Interface (TUI) utility built with **Python** and **Rich**. It is designed for developers, hackers, and gamers who need an aesthetic and interactive companion to balance screen time, pomodoro rest breaks, and sleep routines.

Featuring a real-time ASCII sleeping avatar with dynamic floating `"Z z z..."` particle animations, live countdown timers, randomized developer wellness tips, and graceful signal handling.

## ✨ Key Features

- 🖥️ **Modern Hacker/Dev TUI:** Beautiful panels and color palettes (Catppuccin Mocha / Cyberpunk) rendered via `rich.live.Live`.
- 💤 **Real-Time ASCII Sleep Animation:** Multi-frame character expressions with floating *Zzz* physics.
- ⏱️ **Flexible Timers & Countdown:** Built-in presets (Pomodoro, Power Nap, Standard Sleep) and custom duration parser (`25m`, `1h`, `45s`).
- 💡 **Developer Wellness Tips:** Randomized health & coding ergonomics tips rotated during rest sessions.
- 📦 **Clean Modular Architecture:** Strict separation of concerns (`config.py`, `utils.py`, `ui.py`, `main.py`) with 100% Type Hinting and Google-style docstrings.
- ⚡ **Graceful Exit:** Safe termination on `Ctrl+C` with a session summary report.

---

## 🧰 Tech Stack

| Component | Technology |
| :--- | :--- |
| **Language** | Python 3.8+ |
| **TUI Framework** | [Rich](https://github.com/Textualize/rich) `>=13.7.0` |
| **Packaging** | PyInstaller |

---

## 🛠️ Installation

### 1. Clone the repository
```bash
git clone https://github.com/KiandrAHD/boboi-or-sleep.git
cd boboi-or-sleep
```

### 2. (Recommended) Create & Activate Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 🚀 Usage

### 1. Interactive Menu
Simply launch the application to open the interactive selection menu:
```bash
python main.py
```

### 2. Command-Line Arguments
You can also launch specific modes directly:

```bash
# Set a 25-minute Pomodoro rest session
python main.py -t 25m

# Set a 1-hour sleep session
python main.py -t 1h

# Infinite sleep mode (runs until Ctrl+C)
python main.py -i

# Custom frame rate (FPS)
python main.py -t 20m --fps 15
```

---

## 📦 Deployment / Build Standalone `.exe`

To compile this application into a standalone single-file Windows executable (`.exe`):

```bash
pyinstaller --onefile --name "boboi-or-sleep" --console --clean main.py
```
> The compiled binary will be available in the `dist/` directory.

---

## 📁 Project Structure

```
boboi-or-sleep/
│
├── config.py            # Themes, color palettes, ASCII art frames & constants
├── utils.py             # Type-hinted helper functions, time parsers & wellness tips
├── ui.py                # Rich layouts, panels, progress bars & live frame builders
├── main.py              # CLI entrypoint, argument parser & live loop controller
├── boboi.py             # Backward-compatibility alias launcher
├── requirements.txt     # Production dependencies
└── README.md            # Comprehensive project documentation
```

---

## 📜 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

# 🇮🇩 Bahasa Indonesia

## 📖 Ikhtisar

**BoBoi-or-Sleep** adalah aplikasi Terminal User Interface (TUI) modern yang dibangun menggunakan **Python** dan library **Rich**. Didesain khusus untuk para developer, programmer, dan gamer yang membutuhkan asisten istirahat interaktif berpenampilan aesthetic untuk menyeimbangkan waktu coding dengan waktu tidur/istirahat.

Dilengkapi animasi real-time avatar tidur ASCII dengan partikel melayang *"Z z z..."*, timer countdown interaktif, tips kesehatan ngoding, dan penanganan sinyal `Ctrl+C` yang rapi.

## ✨ Fitur Utama

- 🖥️ **Tampilan Terminal Modern:** Panel dan palet warna bergaya Catppuccin / Cyberpunk bertenaga `rich.live.Live`.
- 💤 **Animasi Real-Time Avatar Tidur:** Variasi ekspresi wajah dan efek *Zzz* melayang dinamis.
- ⏱️ **Timer & Countdown Fleksibel:** Preset siap pakai (Pomodoro 5 Menit, Power Nap 20 Menit, Sleep Mode 30 Menit) atau durasi kustom (`25m`, `1h`, `45s`).
- 💡 **Developer Wellness Tips:** Tips kesehatan mata dan ergonomis ngoding yang berganti otomatis.
- 📦 **Arsitektur Modular:** Kode terstruktur rapi (`config.py`, `utils.py`, `ui.py`, `main.py`) dengan Type Hinting lengkap dan Docstrings standar industri.
- ⚡ **Graceful Shutdown:** Ringkasan sesi istirahat otomatis saat ditekan `Ctrl+C`.

---

## 🛠️ Panduan Instalasi & Menjalankan

```bash
# 1. Klon repository
git clone https://github.com/KiandrAHD/boboi-or-sleep.git
cd boboi-or-sleep

# 2. Buat & aktifkan virtual environment (Opsional tapi disarankan)
python -m venv venv
venv\Scripts\activate  # Untuk Windows

# 3. Install dependensi
pip install -r requirements.txt

# 4. Jalankan program
python main.py
```

### Opsi CLI Cepat:
```bash
# Istirahat 20 menit
python main.py -t 20m

# Mode tidur tanpa batas
python main.py -i
```

---

## 📦 Build Menjadi File `.exe` (PyInstaller)

Jalankan satu baris perintah berikut untuk mengubah script menjadi file executable tunggal:

```bash
pyinstaller --onefile --name "boboi-or-sleep" --console --clean main.py
```

File `.exe` siap pakai akan otomatis dibuat di dalam folder `dist/`.

---

## 📜 Lisensi

Proyek ini dilisensikan di bawah **MIT License**. Dibuat oleh **[KiandrAHD](https://github.com/KiandrAHD)** 🚀