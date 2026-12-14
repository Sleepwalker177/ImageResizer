@echo off
cd /d "%~dp0"

echo ========================================
echo ImageResizer - Windows Build
echo ========================================

".venv\Scripts\python.exe" -m PyInstaller ^
    --noconfirm ^
    --clean ^
    --onefile ^
    --windowed ^
    --name ImageResizer ^
    image_resizer.py

if errorlevel 1 (
    echo Build failed.
    pause
    exit /b 1
)

echo ========================================
echo Build completed successfully.
echo Output: dist\ImageResizer.exe
echo ========================================

explorer "%~dp0dist"
pause