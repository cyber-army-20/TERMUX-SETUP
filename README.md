<h1 align="center">🚀 TERMUX SETUP</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Language-Python-blue?style=for-the-badge&logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Platform-Termux-green?style=for-the-badge&logo=android" alt="Termux">
  <img src="https://img.shields.io/badge/Version-1.3-orange?style=for-the-badge" alt="Version 1.3">
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="License MIT">
  <img src="https://img.shields.io/badge/Made%20in-Bangladesh-006a4e?style=for-the-badge" alt="Made in Bangladesh">
  <img src="https://img.shields.io/badge/Open%20Source-Yes-brightgreen?style=for-the-badge" alt="Open Source">
</p>

---

## 📋 Description

**TERMUX SETUP** is a Python-based command-line utility that automates the installation of a predefined collection of Termux packages and Python modules.

It provides a simple interactive menu to start the setup, display package and module installation commands, and open the project's Telegram and YouTube links.

---

## ✨ Features

- 📦 Installs 15 predefined Termux packages.
- 🐍 Installs 14 listed Python modules.
- ⚡ Displays a live spinner while installation commands run.
- 🎨 Provides a colorful terminal interface and ASCII banner.
- 🔄 Runs `pkg update` and `pkg upgrade` before installation.
- 📱 Requests Termux storage permission.
- 📋 Shows all package and module installation commands.
- 🔗 Provides quick access to the project's Telegram and YouTube pages.


---

![Termux-setup](https://github.com/cyber-army-20/TERMUX-SETUP/blob/1028510afa31d4a49facf626e1c0cd2860720237/Files/Setup.gif)

---

## ⚙️ Requirements

- Android device with Termux installed.
- Python 3 available in Termux.
- Internet connection.
- Permission to access shared storage when prompted.

---

## 📥 Installation

Update Termux packages:

```bash
pkg update -y
pkg upgrade -y
```

Install Python and Git:

```bash
pkg install python git -y
```

Clone the repository:

```bash
git clone https://github.com/cyber-army-20/TERMUX-SETUP.git
```

Open the project directory:

```bash
cd TERMUX-SETUP
```

Run the setup script:

```bash
python setup.py
```

---

## 🚀 Usage

1. Open Termux.
2. Navigate to the directory containing `setup.py`.
3. Run the script:

   ```bash
   python setup.py
   ```

4. Choose an option from the interactive menu:

   | Option | Action |
   |---|---|
   | `01` | Start setup |
   | `02` | Show package and module commands |
   | `TG` | Open Telegram channel |
   | `YT` | Open YouTube channel |
   | `CO` | Open contact page |
   | `00` | Exit |

5. If you select **Start Setup**, allow storage access when requested. The script then updates Termux and attempts to install the listed packages and modules.

---

## 📦 Termux Packages

The following package names are defined in the `pkgs` list in `setup.py`.

| # | Package | Installation command |
|---:|---|---|
| 1 | `php` | `pkg install php -y` |
| 2 | `openssh` | `pkg install openssh -y` |
| 3 | `curl` | `pkg install curl -y` |
| 4 | `figlet` | `pkg install figlet -y` |
| 5 | `nmap` | `pkg install nmap -y` |
| 6 | `java` | `pkg install java -y` |
| 7 | `ruby` | `pkg install ruby -y` |
| 8 | `zip` | `pkg install zip -y` |
| 9 | `unzip` | `pkg install unzip -y` |
| 10 | `wget` | `pkg install wget -y` |
| 11 | `tor` | `pkg install tor -y` |
| 12 | `python2` | `pkg install python2 -y` |
| 13 | `espeak` | `pkg install espeak -y` |
| 14 | `rust` | `pkg install rust -y` |
| 15 | `tur-repo` | `pkg install tur-repo -y` |

---

## 🐍 Python Modules

The following module names are defined in the `modules` list in `setup.py`.

| # | Module | Installation command |
|---:|---|---|
| 1 | `bs4` | `pip install bs4` |
| 2 | `faker` | `pip install faker` |
| 3 | `mechanize` | `pip install mechanize` |
| 4 | `httpx` | `pip install httpx` |
| 5 | `requests` | `pip install requests` |
| 6 | `rich` | `pip install rich` |
| 7 | `Flask` | `pip install Flask` |
| 8 | `fake_email` | `pip install fake_email` |
| 9 | `pyzipper` | `pip install pyzipper` |
| 10 | `bcrypt` | `pip install bcrypt` |
| 11 | `httplib2` | `pip install httplib2` |
| 12 | `pycurl` | `pip install pycurl` |
| 13 | `user_agent` | `pip install user_agent` |

---

## 📊 Package Summary

| Category | Count |
|---|---:|
| Termux packages | 15 |
| Python module entries | 13 |
| Total entries | 28 |

---

## ⚠️ Notes

- Installation success depends on package availability, repository configuration, Python compatibility, and network connectivity.
- Some package names or versions may no longer be available in current Termux repositories.
- The script prints an overall completion message after attempting the installations; check each individual result to confirm whether it succeeded.
- The script uses `xdg-open` to open the project's YouTube and Telegram pages.

---

## 📞 Credits & Contact

<p align="center">
  <a href="https://t.me/Cyber_Army_Chat_Bot"><img src="https://img.shields.io/badge/Contact-Cyber%20Army-blue?style=for-the-badge&logo=telegram" alt="Contact Cyber Army"></a>
  <a href="https://youtube.com/@cyber_army_2.0"><img src="https://img.shields.io/badge/YouTube-Cyber%20Army%202.0-red?style=for-the-badge&logo=youtube" alt="Cyber Army YouTube"></a>
  <a href="https://t.me/Cyber_Army_2_0"><img src="https://img.shields.io/badge/Channel-Cyber%20Army%202.0-26A5E4?style=for-the-badge&logo=telegram" alt="Cyber Army Telegram Channel"></a>
</p>

<p align="center">
  **Created by Cyber Army**
</p>

<p align="center">
  <a href="https://github.com/cyber-army-20">GitHub</a>
</p>
