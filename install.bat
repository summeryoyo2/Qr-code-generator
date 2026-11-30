@echo off
setlocal EnableExtensions
chcp 65001 >nul
title QR Code Generator - Installer
cd /d "%~dp0"

echo ========================================================
echo    QR Code Generator - ติดตั้งระบบและไลบรารีอัตโนมัติ
echo ========================================================
echo.

set "PY_CMD="

python -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 7) else 1)" >nul 2>&1
if not errorlevel 1 set "PY_CMD=python"
if defined PY_CMD goto :found_python

py -3 -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 7) else 1)" >nul 2>&1
if not errorlevel 1 set "PY_CMD=py -3"
if defined PY_CMD goto :found_python

for /d %%D in ("%LocalAppData%\Programs\Python\Python3*" "%ProgramFiles%\Python3*") do (
    if exist "%%~fD\python.exe" (
        "%%~fD\python.exe" -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 7) else 1)" >nul 2>&1
        if not errorlevel 1 (
            set "PATH=%%~fD;%%~fD\Scripts;%PATH%"
            set "PY_CMD=python"
        )
    )
)
if defined PY_CMD goto :found_python

echo [!] ไม่พบ Python 3 ในเครื่อง กำลังตรวจสอบการติดตั้งผ่าน winget...
where winget >nul 2>&1
if errorlevel 1 goto :no_python

winget install -e --id Python.Python.3.12 --scope user --accept-package-agreements --accept-source-agreements
for /d %%D in ("%LocalAppData%\Programs\Python\Python3*" "%ProgramFiles%\Python3*") do (
    if exist "%%~fD\python.exe" (
        "%%~fD\python.exe" -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 7) else 1)" >nul 2>&1
        if not errorlevel 1 (
            set "PATH=%%~fD;%%~fD\Scripts;%PATH%"
            set "PY_CMD=python"
        )
    )
)
if defined PY_CMD goto :found_python

:no_python
echo.
echo [ERROR] ไม่พบโปรแกรม Python 3 ในเครื่องของคุณ
echo กรุณาดาวน์โหลดและติดตั้ง Python จาก: https://www.python.org/downloads/
echo (สำคัญ: ตอนติดตั้งให้ติ๊กถูกช่อง "Add python.exe to PATH" ด้วย)
echo หลังจากติดตั้ง Python เสร็จแล้ว ให้กลับมาเปิด install.bat อีกครั้ง
echo.
if /i not "%~1"=="--no-pause" pause
exit /b 1

:found_python
echo [1/3] พบ Python พร้อมใช้งาน:
%PY_CMD% --version
echo.

echo [2/3] กำลังตรวจสอบ pip และติดตั้งไลบรารี (qrcode, Pillow)...
%PY_CMD% -m ensurepip --upgrade >nul 2>&1
%PY_CMD% -m pip install --upgrade pip --disable-pip-version-check >nul 2>&1

%PY_CMD% -m pip install -r "%~dp0requirements.txt"
if not errorlevel 1 goto :verify_install

echo.
echo [!] กำลังลองติดตั้งแบบ --user แทน...
%PY_CMD% -m pip install --user -r "%~dp0requirements.txt"
if errorlevel 1 goto :install_failed

:verify_install
echo.
echo [3/3] กำลังตรวจสอบความสมบูรณ์ของไลบรารี...
%PY_CMD% -c "import qrcode, PIL; print('  - qrcode :', getattr(qrcode, '__version__', 'OK')); print('  - Pillow :', PIL.__version__)"
if errorlevel 1 goto :install_failed

echo.
echo ========================================================
echo    ติดตั้งสำเร็จเรียบร้อย! พร้อมใช้งานแล้ว
echo    วิธีใช้: ดับเบิลคลิกไฟล์ run.bat เพื่อเริ่มสร้าง QR Code
echo ========================================================
echo.
if /i not "%~1"=="--no-pause" pause
exit /b 0

:install_failed
echo.
echo [ERROR] ติดตั้งไลบรารีไม่สำเร็จ กรุณาตรวจสอบอินเทอร์เน็ตแล้วลองใหม่อีกครั้ง
echo.
if /i not "%~1"=="--no-pause" pause
exit /b 1
