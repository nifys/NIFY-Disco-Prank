@echo off
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m PyInstaller --noconfirm --clean --onefile --windowed ^
  --name NIFY-PrankScreen ^
  --add-data "prank.png;." ^
  --add-data "sound.mp3;." main.py
echo.
echo EXE is in dist\NIFY-PrankScreen.exe
pause
