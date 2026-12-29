@echo off
python -m pip install -r requirements.txt
pyinstaller --noconfirm --onefile --windowed --name NIFY-Disco --add-data "assets;assets" main.py
pause
