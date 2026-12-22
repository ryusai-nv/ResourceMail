# Setup

## Requirements

- Python 3.14+
- PySide6
- Google API Client
- Google Auth OAuthlib

## Installation

Clone the repository:

```bash
git clone https://github.com/ryusai-nv/ResourceMail.git
cd ResourceMail
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run

```bash
python ResourceMail.py
```

## Build

To build the application using PyInstaller:

```bash
python -m PyInstaller --onefile --noconsole --icon logo.ico --add-data "MODULES:MODULES" --add-data "MAIN:MAIN" --add-data "UI:UI" ResourceMail.py
```

Note: The build command above is for Linux. Windows uses a different path separator for `--add-data`.
