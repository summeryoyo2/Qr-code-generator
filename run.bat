@echo off
setlocal EnableExtensions
chcp 65001 >nul
title QR Code Generator
cd /d "%~dp0"

set "PY_CMD="

python -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 7) else 1)" >nul 2>&1
if not errorlevel 1 set "PY_CMD=python"
if defined PY_CMD goto :run_app

py -3 -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 7) else 1)" >nul 2>&1
if not errorlevel 1 set "PY_CMD=py -3"
if defined PY_CMD goto :run_app

for /d %%D in ("%LocalAppData%\Programs\Python\Python3*" "%ProgramFiles%\Python3*") do (
    if exist "%%~fD\python.exe" (
        "%%~fD\python.exe" -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 7) else 1)" >nul 2>&1
        if not errorlevel 1 (
            set "PATH=%%~fD;%%~fD\Scripts;%PATH%"
            set "PY_CMD=python"
        )
    )
)
if defined PY_CMD goto :run_app

echo [ERROR] ไม่พบโปรแกรม Python 3 ในเครื่อง
echo กรุณาดับเบิลคลิกไฟล์ install.bat เพื่อติดตั้งก่อนใช้งาน
echo.
pause
exit /b 1

:run_app
%PY_CMD% "%~dp0qrcodegen.py" %*
if errorlevel 1 (
    echo.
    echo [!] โปรแกรมหยุดทำงานเนื่องจากเกิดข้อผิดพลาด กรุณารัน install.bat แล้วลองใหม่
    pause
    exit /b 1
)
exit /b 0
