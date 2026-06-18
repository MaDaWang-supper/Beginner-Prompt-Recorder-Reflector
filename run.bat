@echo off
chcp 65001 >nul 2>&1
cd /d "%~dp0"
"C:\Users\ASUS\AppData\Local\Programs\Python\Python312\python.exe" main.py
pause
