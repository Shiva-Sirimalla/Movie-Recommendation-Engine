@echo off
cd /d %~dp0..
python -m venv venv
call venv\Scripts\activate.bat
pip install -r requirements.txt
python -m src.train
echo Setup complete! Run: python run_app.py
pause
