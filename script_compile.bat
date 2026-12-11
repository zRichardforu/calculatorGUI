@echo off
set "DIR=%~dp0"
"pyinstaller" --onedir --name Calculator "%DIR%main.py" %*
if %errorlevel% neq 0 exit /b %errorlevel%