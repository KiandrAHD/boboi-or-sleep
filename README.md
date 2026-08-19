# 💤 boboi-or-sleep

**Balancing Game Time & Sleep Time – Where Fun Meets Rest.**

![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue.svg)
![Pygame](https://img.shields.io/badge/Pygame-2.x-9cf.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![GitHub Issues](https://img.shields.io/github/issues/KiandrAHD/boboi-or-sleep.svg)
![GitHub Stars](https://img.shields.io/github/stars/KiandrAHD/boboi-or-sleep.svg?style=social)

A fun interactive mini-game / decision-making utility that helps you balance productive-fun time against rest & sleep routines. Watch a sleepy character drift off with animated "Zzz…" while you decide: *BoBoi* (play) or *Sleep* 😴

---

## 🌐 Language / Bahasa

- [🇬🇧 English](#-english)
- [🇮🇩 Bahasa Indonesia](#-bahasa-indonesia)

---

# 🇬🇧 English

## 📖 Overview

**boboi-or-sleep** (aka *"BoBoi / Play or Sleep"*) is a playful desktop experiment built with **Python + Pygame**. It visualizes the eternal struggle between wanting to keep playing and the need to rest.

The current demo renders a cute character with closed eyes drifting to sleep, while animated "Z z z…" text floats upward – a relaxing, minimal animation loop at 60 FPS.

The long-term vision: turn this into a full mini-game where **your choices** decide whether the character (or you) keeps playing or goes to sleep – with timers, scoring, and activity logs.

## ✨ Key Features

- 🎮 **Interactive decision-making** – choose between "BoBoi" (play) or "Sleep" (future scope)
- 🎨 **Fun animations & visuals** – hand-drawn vector-style character (circles & arcs) via Pygame
- ⏱️ **Smooth 60 FPS loop** – relaxing infinite animation of floating "Zzz"
- 💤 **Sleep-themed UI** – cozy dark background with soft pastel colors
- 🔧 **Lightweight & hackable** – single-file demo, easy to extend

## 🧰 Tech Stack & Prerequisites

- **Language:** Python 3.8+
- **Library:** Pygame 2.x
- **Tooling:** pip / venv (recommended)

| Dependency | Version |
| ---------- | ------- |
| Python     | 3.8+    |
| Pygame     | 2.0+    |

## 🕹️ How to Use

| Action                    | Result                                 |
| ------------------------- | -------------------------------------- |
| Close the window (X)      | Quits the game                         |
| Watch the animation       | Character sleeps, "Zzz" floats upward  |
| (Future) Press SPACE      | Toggle between "BoBoi" and "Sleep"     |

## 🛠️ Installation & Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/KiandrAHD/boboi-or-sleep.git
cd boboi-or-sleep
```

### 2. (Recommended) Create a virtual environment
```bash
python -m venv venv
```

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

> *If a `requirements.txt` doesn't exist yet, install Pygame directly:* `pip install pygame`

### 4. Run the game
```bash
python boboi.py
```

## 📁 Project Structure

```
boboi-or-sleep/
│
├── boboi.py             # Main Pygame script (animation loop)
├── requirements.txt     # Python dependencies (optional)
├── README.md            # This file
└── assets/              # (Future) images, sounds, fonts
    ├── images/          # Sprites & backgrounds
    ├── sounds/          # Sound effects & music
    └── fonts/           # Custom fonts
```

## 🤝 Contributing

Contributions are welcome! Feel free to submit issues, feature requests, or pull requests.

1. Fork the repo
2. Create your feature branch (`git checkout -b feature/awesome-idea`)
3. Commit your changes (`git commit -m 'Add some awesome idea'`)
4. Push to the branch (`git push origin feature/awesome-idea`)
5. Open a Pull Request

## 📜 License

This project is licensed under the **MIT License** – see the [LICENSE](LICENSE) file for details.

**Author:** [KiandrAHD](https://github.com/KiandrAHD) 🚀

---

# 🇮🇩 Bahasa Indonesia

## 📖 Ikhtisar

**boboi-or-sleep** (alias *"BoBoi / Main atau Tidur"*) adalah eksperimen desktop yang menyenangkan, dibangun dengan **Python + Pygame**. Program ini menggambarkan perjuangan abadi antara keinginan untuk terus bermain dengan kebutuhan untuk beristirahat.

Demo saat ini menampilkan karakter lucu dengan mata terpejam yang tertidur, dengan animasi teks "Z z z…" yang melayang ke atas – animasi loop yang santai dan minimalis pada 60 FPS.

Visi jangka panjangnya: mengubah ini menjadi mini-game lengkap di mana **pilihan Anda** menentukan apakah karakter (atau Anda) terus bermain atau pergi tidur – lengkap dengan timer, skor, dan log aktivitas.

## ✨ Fitur Utama

- 🎮 **Pengambilan keputusan interaktif** – pilih antara "BoBoi" (main) atau "Tidur" (ruang lingkup masa depan)
- 🎨 **Animasi & visual yang seru** – karakter bergaya vektor buatan tangan (lingkaran & busur) via Pygame
- ⏱️ **Loop 60 FPS yang mulus** – animasi tanpa batas dari "Zzz" yang melayang
- 💤 **Tampilan bertema tidur** – latar gelap yang nyaman dengan warna pastel lembut
- 🔧 **Ringan & mudah dimodifikasi** – demo satu file, mudah dikembangkan

## 🧰 Tech Stack & Prasyarat

- **Bahasa:** Python 3.8+
- **Library:** Pygame 2.x
- **Perkakas:** pip / venv (disarankan)

| Dependensi | Versi   |
| ---------- | ------- |
| Python     | 3.8+    |
| Pygame     | 2.0+    |

## 🕹️ Cara Menggunakan

| Aksi                      | Hasil                                  |
| ------------------------- | --------------------------------------- |
| Tutup jendela (X)         | Keluar dari permainan                   |
| Tonton animasinya         | Karakter tertidur, "Zzz" melayang ke atas |
| (Masa depan) Tekan SPASI  | Beralih antara "BoBoi" dan "Tidur"       |

## 🛠️ Instalasi & Memulai

### 1. Klon repositori
```bash
git clone https://github.com/KiandrAHD/boboi-or-sleep.git
cd boboi-or-sleep
```

### 2. (Disarankan) Buat virtual environment
```bash
python -m venv venv
```

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### 3. Instal dependensi
```bash
pip install -r requirements.txt
```

> *Jika `requirements.txt` belum ada, instal Pygame langsung:* `pip install pygame`

### 4. Jalankan permainan
```bash
python boboi.py
```

## 📁 Struktur Proyek

```
boboi-or-sleep/
│
├── boboi.py             # Skrip utama Pygame (looping animasi)
├── requirements.txt     # Dependensi Python (opsional)
├── README.md            # File ini
└── assets/              # (Masa depan) gambar, suara, font
    ├── images/          # Sprite & latar belakang
    ├── sounds/          # Efek suara & musik
    └── fonts/           # Font kustom
```

## 🤝 Berkontribusi

Kontribusi sangat diterima! Jangan ragu untuk mengajukan isu, permintaan fitur, atau pull request.

1. Fork repositori
2. Buat branch fitur Anda (`git checkout -b fitur/ide-keren`)
3. Commit perubahan Anda (`git commit -m 'Tambahkan ide keren'`)
4. Push ke branch (`git push origin fitur/ide-keren`)
5. Buka Pull Request

## 📜 Lisensi

Proyek ini dilisensikan di bawah **Lisensi MIT** – lihat file [LICENSE](LICENSE) untuk detailnya.

**Penulis:** [KiandrAHD](https://github.com/KiandrAHD) 🚀