<h1 align="center">⚡ TERMUX SETUP</h1>

<p align="center">
  <b>Automated Termux Package & Python Module Installer</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Version-1.3-brightgreen?style=for-the-badge" alt="Version 1.3">
  <img src="https://img.shields.io/badge/Language-Python-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Platform-Termux-black?style=for-the-badge" alt="Termux">
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="MIT License">
  <img src="https://img.shields.io/badge/Made%20in-Bangladesh-red?style=for-the-badge" alt="Made in Bangladesh">
</p>

---

## 📋 Description

**TERMUX SETUP** is a Python-based automation script that helps prepare a Termux environment by updating packages and installing a predefined collection of Termux packages and Python modules.

It provides a simple menu-driven interface, animated installation status, and quick access to the Cyber Army community links.

**Version:** `1.3`

## ✨ Features

- ⚡ Automatically updates and upgrades Termux packages.
- 📦 Installs 15 predefined Termux packages.
- 🐍 Installs 13 predefined Python modules using `pip`.
- 📋 Displays all package and module installation commands.
- 🎨 Colorful terminal interface with an animated spinner.
- 🔄 Shows installation success or failure for each item.
- 📞 Quick access to Telegram, YouTube, and contact links.
- 📱 Designed for the Termux Android terminal environment.

## ⚙️ Requirements

- Android device
- [Termux](https://termux.dev/) installed
- Internet connection
- Python 3
- Sufficient storage space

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

**4. Open the project directory:**

```bash
cd TERMUX-SETUP
```

**5. Run the setup script:**

```bash
python setup.py
```

> If you already have the `setup.py` file, save it in your preferred directory and run it with `python setup.py`.

## 💻 Usage

1. Launch the script:

   ```bash
   python setup.py
   ```

2. The script opens the Cyber Army YouTube channel and then displays the main menu.
3. Select an option from the menu:

   | Option | Description |
   |:---:|---|
   | `01` | Start the complete setup process |
   | `02` | Show all package and module installation commands |
   | `TG` | Open the Telegram channel |
   | `YT` | Open the YouTube channel |
   | `CO` | Open the contact link |
   | `00` | Exit the script |

4. For a complete setup, choose `01`.
5. Allow storage access if Termux requests permission.
6. Wait for the package and Python module installation process to finish.

## 📦 Packages & Modules

### Termux Packages

The script attempts to install these packages using `pkg`:

| No. | Package | Purpose |
|:---:|---|---|
| 01 | `php` | PHP runtime |
| 02 | `openssh` | SSH client and server tools |
| 03 | `curl` | Transfer data using URLs |
| 04 | `figlet` | Generate ASCII text banners |
| 05 | `nmap` | Network discovery and security auditing |
| 06 | `java` | Java runtime and development tools |
| 07 | `ruby` | Ruby programming language |
| 08 | `zip` | Create ZIP archives |
| 09 | `unzip` | Extract ZIP archives |
| 10 | `wget` | Download files from the web |
| 11 | `tor` | Connect to the Tor network |
| 12 | `python2` | Python 2 interpreter package |
| 13 | `espeak` | Text-to-speech utility |
| 14 | `rust` | Rust programming language toolchain |
| 15 | `tur-repo` | Additional Termux package repository |

### Python Modules

The script attempts to install these modules using `pip`:

| No. | Module | Purpose |
|:---:|---|---|
| 01 | `bs4` | HTML parsing interface (Beautiful Soup) |
| 02 | `faker` | Generate fake test data |
| 03 | `mechanize` | Programmatic browser-like interaction |
| 04 | `httpx` | HTTP client |
| 05 | `requests` | HTTP requests |
| 06 | `rich` | Rich terminal formatting |
| 07 | `Flask` | Web application framework |
| 08 | `fake_email` | Fake email-related package |
| 09 | `pyzipper` | ZIP archive support with encryption |
| 10 | `bcrypt` | Password hashing |
| 11 | `httplib2` | HTTP client library |
| 12 | `pycurl` | Python interface for libcurl |
| 13 | `user_agent` | User-agent utilities |

> **Note:** Package availability and compatibility may vary depending on your Termux version, repository configuration, and Python environment. The script attempts each installation separately; an individual package or module may fail.

## 🎬 Example / Demo

নিচে দেখুন টুলটি বাস্তবে কীভাবে কাজ করে 👇

<p align="center">
  <img src="https://github.com/cyber-army-20/TERMUX-SETUP/blob/1028510afa31d4a49facf626e1c0cd2860720237/Files/Setup.gif" alt="Termux Setup Demo" width="100%">
</p>

## 📄 License

This project is licensed under the **MIT License**.

Copyright (c) 2026 Cyber Army.

You are free to use, copy, modify, merge, publish, distribute, sublicense, and sell copies of this software, subject to the MIT License terms.

## 📞 Credits & Contact

<p align="center">
  <b>Developed with ❤️ by Cyber Army</b>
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
  ⭐ If you find this project useful, consider giving it a star on GitHub!
</p>
