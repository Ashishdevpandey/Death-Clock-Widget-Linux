# Death Clock Widget (Linux)

A transparent, desktop widget version of the Death Clock, built with Python and PyQt6.

## Features
- Fully transparent background
- Draggable widget
- Real-time countdown to your "Death Date"
- Vintage clock design

## Prerequisites
- Linux (tested on Fedora/KDE, but should work on most distros)
- Python 3
- `pip`

## Installation

1.  **Clone the repository:**
    ```bash
    git clone git@github.com:Ashishdevpandey/Death-Clock-Widget-Linux.git
    cd Death-Clock-Widget-Linux
    ```
    (Or just navigate to this directory if you already have it)

2.  **Set up the Virtual Environment:**
    The project relies on a virtual environment to manage dependencies (`PyQt6`, `PyQt6-WebEngine`) without affecting your system Python.
    
    If the `.venv` directory does not exist or you are setting up fresh:
    ```bash
    python3 -m venv .venv
    ./.venv/bin/pip install PyQt6 PyQt6-WebEngine
    ```

## Usage

1.  **Run the Widget:**
    You can use the provided helper script:
    ```bash
    ./run_widget.sh
    ```
    Or run it manually using the virtual environment python:
    ```bash
    ./.venv/bin/python main.py
    ```

2.  **Configuration:**
    - **Death Date**: The date is currently stored in `widget.html` or browser local storage. You can edit the `defaultDeathDate` variable in `widget.html` to permanently set your target date.
    - **Position**: Simply drag the widget to your desired location on the desktop.

## Files
- `main.py`: The Python entry point that creates the transparency window.
- `widget.html`: The HTML/CSS/JS source for the clock face.
- `run_widget.sh`: Convenience script to launch the widget.

## License
[MIT](LICENSE) (or whichever license you prefer)
