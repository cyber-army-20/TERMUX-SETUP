<h1 align="center">⚡ TERMUX SETUP</h1>

<p align="center">
  <b>Automated Termux Package & Python Module Installer</b>
</p>

<p align="center">
  ![Author](https://img.shields.io/badge/Author-CyberArmy-cyan?style=for-the-badge)
  <img src="https://img.shields.io/badge/Author-Cyber20%Army-cyan?style=for-the-badge">
  <img src="https://img.shields.io/badge/Version-1.3-orange?style=for-the-badge">
  <img src="https://img.shields.io/badge/Language-Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Platform-Termux-black?style=for-the-badge" alt="Platform: Termux">
  <img src="https://img.shields.io/badge/License-MIT-orange?style=for-the-badge" alt="MIT License">
  <img src="https://img.shields.io/badge/Made%20in-Bangladesh-006A4E?style=for-the-badge" alt="Made in Bangladesh">
  <img src="https://img.shields.io/badge/Open%20Source-Yes-success?style=for-the-badge" alt="Open Source">
</p>

---

## 📋 Description

**TERMUX SETUP** is a Python-based command-line utility that automates the installation of commonly used Termux packages and Python modules.

It provides a menu-driven interface to run system updates, install a predefined package and module collection, and display the installation commands. The script also includes a terminal spinner and colored status messages to show installation progress.

## ✨ Features

- ⚡ Updates and upgrades installed Termux packages.
- 📦 Installs 15 predefined Termux packages.
- 🐍 Installs 13 predefined Python packages through `pip`.
- 📃 Displays the package and Python module installation commands.
- 🎨 Uses colored terminal output and an animated installation spinner.
- 📊 Reports the success or failure of each individual installation attempt.
- 🔗 Provides menu shortcuts to the Cyber Army Telegram channel, YouTube channel, and contact page.
- 📱 Built for use in the Termux Android terminal.

## ⚙️ Requirements

- Android device with Termux installed.
- Python 3 available in Termux.
- Active internet connection.
- Working Termux package repositories.
- Sufficient storage space for the selected packages and dependencies.

## 🚀 Installation

**1. Update Termux:**

```bash
pkg update -y && pkg upgrade -y
```

**2. Install Python and Git:**

```bash
pkg install python git -y
```

**3. Clone the repository:**

```bash
git clone https://github.com/cyber-army-20/TERMUX-SETUP.git
```

**4. Enter the project directory:**

```bash
cd TERMUX-SETUP
```

**5. Run the script:**

```bash
python setup.py
```

## 🎬 Example

The following GIF demonstrates the Termux Setup interface and workflow.

<p align="center">
  <img src="https://github.com/cyber-army-20/TERMUX-SETUP/blob/1028510afa31d4a49facf626e1c0cd2860720237/Files/Setup.gif" alt="Termux Setup Demo" width="100%">
</p>


## 💻 Usage

1. Start the script:

   ```bash
   python setup.py
   ```

2. On startup, the script attempts to open the Cyber Army YouTube channel and then displays the main menu.
3. Enter one of the available menu options:

   | Option | Action |
   |:---:|---|
   | `01` | Start the setup process |
   | `02` | Display all package and module installation commands |
   | `TG` | Open the Telegram channel |
   | `YT` | Open the YouTube channel |
   | `CO` | Open the contact page |
   | `00` | Exit the script |

4. Select `01` to run the setup process.
5. Grant storage permission if Android/Termux requests it.
6. Keep Termux open while the packages and Python modules are being installed.

## 📦 Packages & Modules

### Termux Packages

The script attempts to install the following packages using `pkg`:

| No. | Package | Description |
|:---:|---|---|
| 01 | `php` | PHP runtime |
| 02 | `openssh` | SSH client and server utilities |
| 03 | `curl` | Command-line data transfer utility |
| 04 | `figlet` | ASCII text banner generator |
| 05 | `nmap` | Network discovery and security auditing utility |
| 06 | `java` | Java runtime and development tools |
| 07 | `ruby` | Ruby programming language |
| 08 | `zip` | ZIP archive creation utility |
| 09 | `unzip` | ZIP archive extraction utility |
| 10 | `wget` | Command-line file downloader |
| 11 | `tor` | Tor network client |
| 12 | `python2` | Python 2 interpreter package |
| 13 | `espeak` | Text-to-speech utility |
| 14 | `rust` | Rust programming language toolchain |
| 15 | `tur-repo` | Additional Termux package repository |

### Python Modules

The script attempts to install the following Python packages using `pip`:

| No. | Package | Description |
|:---:|---|---|
| 01 | `bs4` | Beautiful Soup HTML parsing package |
| 02 | `faker` | Fake data generation library |
| 03 | `mechanize` | Browser-like web interaction library |
| 04 | `httpx` | HTTP client library |
| 05 | `requests` | HTTP requests library |
| 06 | `rich` | Rich terminal formatting library |
| 07 | `Flask` | Python web framework |
| 08 | `fake_email` | Fake email-related Python package |
| 09 | `pyzipper` | ZIP archive handling library |
| 10 | `bcrypt` | Password hashing library |
| 11 | `httplib2` | HTTP client library |
| 12 | `pycurl` | Python interface for libcurl |
| 13 | `user_agent` | User-agent utility package |

> **Note:** Package availability and compatibility depend on your Termux repositories, Android environment, and Python version. The script attempts each installation separately. A failed package does not automatically stop the remaining installation attempts.


## 📄 License

This project is licensed under the **MIT License**.

Copyright (c) 2026 Cyber Army.

You may use, copy, modify, merge, publish, distribute, sublicense, and sell copies of the software, subject to the conditions of the MIT License. See the license text in `setup.py` or the repository's license file for details.

## 📞 Credits & Contact

<p align="center">
  <b>Created by Cyber Army</b>
</p>

<p align="center">
  <a href="https://t.me/Cyber_Army_Chat_Bot">
    <img src="https://img.shields.io/badge/Contact-Cyber%20Army-blue?style=for-the-badge&logo=telegram" alt="Contact Cyber Army">
  </a>
  <a href="https://youtube.com/@cyber_army_2.0">
    <img src="https://img.shields.io/badge/YouTube-Cyber%20Army%202.0-red?style=for-the-badge&logo=youtube" alt="Cyber Army YouTube">
  </a>
  <a href="https://t.me/Cyber_Army_2_0">
    <img src="https://img.shields.io/badge/Channel-Cyber%20Army%202.0-26A5E4?style=for-the-badge&logo=telegram" alt="Cyber Army Telegram Channel">
  </a>
</p>

<p align="center">
  ⭐ If you find this project useful, please consider giving it a star on GitHub.
</p>
 
