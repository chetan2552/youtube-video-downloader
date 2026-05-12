# 🎬 YouTube Video Downloader

> **A production-grade, enterprise-level YouTube video batch downloader built with Python and yt-dlp.**  
> Designed for non-technical users — no coding knowledge required.

---

## 📋 Table of Contents

- [Features](#-features)
- [Project Structure](#-project-structure)
- [System Requirements](#-system-requirements)
- [Installation Guide](#-installation-guide-one-time-setup)
- [How to Use](#-how-to-use)
- [Configuration](#-configuration)
- [Troubleshooting](#-troubleshooting)
- [Upload to GitHub](#-how-to-upload-to-github)
- [Advanced Usage](#-advanced-usage)
- [FAQ](#-faq)
- [License](#-license)

---

## ✨ Features

| Feature | Description |
|---|---|
| ✅ Batch Download | Download multiple videos from a simple text file |
| ✅ Best Quality | Automatically selects the best available video + audio |
| ✅ Auto Merge | Merges video and audio streams using FFmpeg |
| ✅ Retry Logic | Automatically retries failed downloads (3 attempts) |
| ✅ Logging | Full timestamped logs saved to file |
| ✅ Config File | Easy JSON configuration — no code editing needed |
| ✅ One-Click Run | Double-click `run.bat` — no terminal needed |
| ✅ Progress Bar | Live download progress in terminal |

---

## 📁 Project Structure

```
youtube-video-downloader/
│
├── src/
│   └── downloader.py        ← Main script (core logic)
│
├── downloads/               ← All downloaded videos saved here
├── logs/                    ← All log files saved here
│
├── links.txt                ← Add your YouTube URLs here (one per line)
├── config.json              ← Settings: output folder, format, retries
├── requirements.txt         ← Python package dependencies
├── run.bat                  ← Double-click to run on Windows
├── .gitignore               ← Files excluded from GitHub
└── README.md                ← This guide
```

---

## 💻 System Requirements

| Software | Required | Download Link |
|---|---|---|
| Python 3.8+ | ✅ Yes | [python.org/downloads](https://www.python.org/downloads/) |
| FFmpeg | ✅ Yes | [gyan.dev/ffmpeg](https://www.gyan.dev/ffmpeg/builds/) |
| Git | 🔵 For GitHub only | [git-scm.com](https://git-scm.com/downloads) |
| Node.js | ❌ Optional | [nodejs.org](https://nodejs.org) |

---

## 🔧 Installation Guide (One-Time Setup)

> ⏱️ Estimated time: **10–15 minutes**

---

### STEP 1 — Install Python

1. Visit 👉 [https://www.python.org/downloads/](https://www.python.org/downloads/)
2. Click **"Download Python 3.x.x"** (latest version)
3. Run the installer
4. ⚠️ **CRITICAL**: Check the box **"Add Python to PATH"** before clicking Install

   ![Python PATH checkbox reminder](https://i.imgur.com/placeholder.png)

5. Click **Install Now**
6. Verify by opening Command Prompt and typing:
   ```
   python --version
   ```
   You should see: `Python 3.x.x`

---

### STEP 2 — Install FFmpeg

FFmpeg is needed to merge video and audio into one file.

1. Visit 👉 [https://www.gyan.dev/ffmpeg/builds/](https://www.gyan.dev/ffmpeg/builds/)
2. Download **`ffmpeg-release-essentials.zip`**
3. Extract the ZIP file
4. Rename the extracted folder to `ffmpeg`
5. Move it to: `C:\ffmpeg`
6. Your folder should look like this:
   ```
   C:\ffmpeg\
   └── bin\
       ├── ffmpeg.exe
       ├── ffprobe.exe
       └── ffplay.exe
   ```

7. **Add FFmpeg to PATH:**
   - Press `Windows Key + S` → Search: **"Environment Variables"**
   - Click **"Edit the system environment variables"**
   - Click **"Environment Variables"**
   - Under **System Variables** → Find `Path` → Click **Edit**
   - Click **New** → Type: `C:\ffmpeg\bin`
   - Click **OK** → **OK** → **OK**

8. **Verify FFmpeg:**
   - Open a NEW Command Prompt window
   - Type: `ffmpeg -version`
   - You should see version information

---

### STEP 3 — Download the Project

**Option A — Download ZIP (Easiest)**
1. Go to the GitHub repository page
2. Click the green **`<> Code`** button
3. Click **"Download ZIP"**
4. Extract the ZIP to your Desktop or Documents

**Option B — Clone with Git**
```bash
git clone https://github.com/YOUR_USERNAME/youtube-video-downloader.git
cd youtube-video-downloader
```

---

### STEP 4 — Set Up the Python Environment

1. Open the project folder
2. Right-click inside the folder → **"Open in Terminal"** (or Command Prompt)
3. Run these commands one by one:

```bash
# Create a virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate

# Install required packages
pip install -r requirements.txt
```

✅ You should see packages installing. This only needs to be done **once**.

---

## ▶️ How to Use

### Method 1 — Double-Click (Easiest)

Simply double-click `run.bat` in the project folder.

> ⚠️ Make sure you've added your links to `links.txt` first!

---

### Method 2 — Terminal

1. Open terminal in the project folder
2. Activate your environment:
   ```bash
   venv\Scripts\activate
   ```
3. Run the script:
   ```bash
   python src/downloader.py
   ```

---

### Adding Video Links

Open `links.txt` and add one YouTube URL per line:

```
https://www.youtube.com/watch?v=dQw4w9WgXcQ
https://www.youtube.com/watch?v=VIDEO_ID_2
https://youtu.be/SHORT_URL
https://www.youtube.com/playlist?list=PLAYLIST_ID
```

> 💡 **Tip:** Lines starting with `#` are treated as comments and skipped.

---

### Output

Downloaded videos are saved in the `downloads/` folder.  
Log files are saved in the `logs/` folder with timestamps.

```
downloads/
├── Video Title 1.mp4
├── Video Title 2.mp4
└── ...

logs/
├── download_2024-01-15.log
└── ...
```

---

## ⚙️ Configuration

Edit `config.json` to customize behavior — **no coding required!**

```json
{
  "output_path": "downloads",
  "log_path": "logs",
  "format": "bv*+ba/best",
  "max_retries": 3,
  "concurrent_downloads": 1,
  "preferred_resolution": "1080p",
  "audio_only": false,
  "skip_existing": true
}
```

| Setting | Default | Description |
|---|---|---|
| `output_path` | `downloads` | Folder where videos are saved |
| `log_path` | `logs` | Folder for log files |
| `format` | `bv*+ba/best` | Video quality format |
| `max_retries` | `3` | How many times to retry a failed download |
| `preferred_resolution` | `1080p` | Target resolution |
| `audio_only` | `false` | Set to `true` to download MP3 audio only |
| `skip_existing` | `true` | Skip already-downloaded videos |

---

## 🛠️ Troubleshooting

### ❌ `python` is not recognized

→ Python is not in PATH. Re-install Python and check **"Add to PATH"**.

### ❌ `ffmpeg` is not recognized

→ FFmpeg is not in PATH. Follow Step 2 again and make sure you added `C:\ffmpeg\bin` to system PATH. **Restart** your terminal after making changes.

### ❌ `No module named yt_dlp`

→ Packages are not installed. Run:
```bash
venv\Scripts\activate
pip install -r requirements.txt
```

### ❌ Download fails / video unavailable

→ The video may be age-restricted, private, or geo-blocked. Check the logs in the `logs/` folder for detailed error messages.

### ❌ Video has no audio / only audio

→ FFmpeg may not be installed correctly. Run `ffmpeg -version` in terminal to verify.

---

## 🌐 How to Upload to GitHub

> This section is for developers who want to share or back up the project.

### Prerequisites

1. Create a free account at [github.com](https://github.com)
2. Install Git: [git-scm.com/downloads](https://git-scm.com/downloads)
3. Verify Git is installed:
   ```bash
   git --version
   ```

---

### STEP 1 — Create a New Repository

1. Log in to [github.com](https://github.com)
2. Click the **`+`** icon (top right) → **"New repository"**
3. Fill in:
   - **Repository name:** `youtube-video-downloader`
   - **Description:** `Batch YouTube video downloader - Python + yt-dlp`
   - **Visibility:** Public or Private (your choice)
4. ⚠️ **Do NOT** check "Add a README file" (we already have one)
5. Click **"Create repository"**
6. Copy the repository URL (looks like: `https://github.com/YOUR_USERNAME/youtube-video-downloader.git`)

---

### STEP 2 — Configure Git (First Time Only)

Open terminal and set your identity:

```bash
git config --global user.name "Your Name"
git config --global user.email "your@email.com"
```

---

### STEP 3 — Initialize & Commit

Open terminal in your project folder:

```bash
# Initialize Git repository
git init

# Add all files
git add .

# Commit with a message
git commit -m "Initial commit - YouTube Video Downloader v1.0"
```

---

### STEP 4 — Push to GitHub

```bash
# Connect to your GitHub repo (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/youtube-video-downloader.git

# Set main as default branch
git branch -M main

# Push to GitHub
git push -u origin main
```

Enter your GitHub **username** and **password** (or Personal Access Token) when prompted.

> 💡 **Note:** GitHub no longer accepts passwords for Git operations. Generate a Personal Access Token at: `GitHub Settings → Developer Settings → Personal Access Tokens`

---

### STEP 5 — Future Updates

After making changes:

```bash
git add .
git commit -m "Describe what you changed"
git push
```

---

### What Files Are Excluded

The `.gitignore` file automatically excludes:

```
venv/           ← Virtual environment (too large to upload)
__pycache__/    ← Python cache files
downloads/      ← Your downloaded videos (private)
logs/           ← Log files
*.pyc           ← Compiled Python files
.env            ← Any secret credentials
```

---

## 🚀 Advanced Usage

### Download Audio Only (MP3)

Set in `config.json`:
```json
"audio_only": true
```

### Create Executable (No Python Required)

Share with others who don't have Python installed:

```bash
pip install pyinstaller
pyinstaller --onefile src/downloader.py
```

The `.exe` file will appear in the `dist/` folder.

### Run on Mac / Linux

Replace `venv\Scripts\activate` with:
```bash
source venv/bin/activate
```

---

## ❓ FAQ

**Q: Is this free to use?**  
A: Yes, completely free and open source.

**Q: Can I download playlists?**  
A: Yes! Paste a playlist URL into `links.txt`.

**Q: Does it work on Mac and Linux?**  
A: Yes, with minor changes to the activation command (see Advanced Usage).

**Q: Can I download private videos?**  
A: Only if you are logged into the account. This requires additional cookie configuration.

**Q: Is downloading YouTube videos legal?**  
A: Laws vary by country and YouTube's Terms of Service. This tool is intended for downloading content you have rights to (e.g., your own videos, Creative Commons licensed content).

---

## 📄 License

This project is licensed under the MIT License — free for personal and commercial use.

---

## 🙌 Credits

Built using:
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) — The core download engine
- [FFmpeg](https://ffmpeg.org/) — Audio/video processing
- Python 3 — Runtime environment

---

*Made with ❤️ for non-technical users who just want their videos.*
