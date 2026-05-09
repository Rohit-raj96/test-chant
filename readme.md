# 🕉️ Shiv Chant 108 - Personalized Mantra MP3 Generator

A Python script that automatically generates a personalized **"Om Namah Shivaya"** chant MP3, repeated 108 times, with a custom blessing prayer at the end.

---

## 💡 What This Project Does

This script was built to explore how online "personalized pandit chanting services" can be replicated using simple Python tools — for free.

Many services charge heavy fees to chant your name 108 times for blessings. This script does the same thing in minutes, at zero cost.

> **Note:** This project is for educational and awareness purposes. It demonstrates the power of automation and Python for audio generation.

---

## 🎵 Output

The script generates 3 files:

| File | Description |
|------|-------------|
| `chant.mp3` | Single "Om Namah Shivaya" recording |
| `ending.mp3` | Personalized blessing prayer with your name |
| `shiv_chant_108.mp3` | ✅ Final combined file (108 chants + ending prayer) |

---

## ⚙️ Prerequisites

### 1. Python Libraries
```bash
pip install gtts pydub
```

### 2. FFmpeg (required by pydub)

**Mac:**
```bash
brew install ffmpeg
```

**Ubuntu/Linux:**
```bash
sudo apt install ffmpeg
```

**Windows:**
Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH.

---

## 🚀 How to Run

### Step 1 — Clone the repo
```bash
git clone https://github.com/Rohit-raj96/test-chant.git
cd test-chant
```

### Step 2 — Create and activate a virtual environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3 — Install dependencies
```bash
pip install gtts pydub
```

### Step 4 — Run the script
```bash
python test_chant.py
```

---

## ✏️ Customization

Open `test_chant.py` and change these two lines:

```python
chant = "Om Namah Shivaya"   # Change the mantra
person_name = "Rohit Garg"    # Change the name for the blessing
```

---

## 🛠️ Tech Stack

- [gTTS](https://pypi.org/project/gTTS/) — Google Text-to-Speech
- [pydub](https://pypi.org/project/pydub/) — Audio manipulation
- [FFmpeg](https://ffmpeg.org/) — Audio processing backend

---

## 🙏 About

Built by **Rohit Raj** while learning Python.

This project was inspired by the realization that many paid online spiritual services may be using simple automation — and that anyone can build the same thing with basic Python knowledge.

> *"Technology is a tool. Use it wisely."*

---

## 📄 License

MIT License — free to use, modify and share.