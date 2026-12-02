
# PassCreator

A lightweight Python password generator that creates a 25-character password and automatically copies it to your clipboard.

![PassCreator icon](icon.png)

## Features

- Generates a 25-character password.
- Uses uppercase and lowercase letters, digits, and punctuation.
- Automatically copies the generated password to your clipboard.
- Simple and lightweight command-line interface.

## Requirements

- Python 3
- `pyperclip`
- A clipboard utility on Linux:
  - `wl-clipboard` for Wayland
  - `xclip` for X11

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/arashmrmra/passcreator.git
cd passcreator
```

### 2. Install system dependencies

**Arch Linux (Wayland):**

```bash
sudo pacman -S python python-pip wl-clipboard
```

**Debian / Ubuntu (Wayland):**

```bash
sudo apt install python3 python3-venv wl-clipboard
```

**Debian / Ubuntu (X11):**

```bash
sudo apt install python3 python3-venv xclip
```

### 3. Create a virtual environment

**Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell):**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### 4. Install Python dependencies

```bash
python -m pip install -r requirements.txt
```

## Usage

**Linux:**

```bash
python3 main.py
```

**Windows:**

```powershell
py main.py
```

The generated password will automatically be copied to your clipboard.

## Screenshot

![PassCreator screenshot](screenshot.png)

## Security Notice

This project is currently experimental and intended for learning purposes.

The current implementation uses Python's `random` module, which is not designed for cryptographically secure password generation. Avoid using this version for important or sensitive accounts.

## License

No license has been specified yet.

