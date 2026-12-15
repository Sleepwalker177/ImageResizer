
@echo off
setlocal
cd /d "%~dp0"

echo ========================================
echo ImageResizer - Release Build
echo ========================================

if not exist ".venv\Scripts\python.exe" (
    echo ERROR: Virtual environment not found.
    pause
    exit /b 1
)

if not exist "version_info.txt" (
    echo ERROR: Version resource not found.
    pause
    exit /b 1
)

".venv\Scripts\python.exe" -m PyInstaller ^
    --noconfirm ^
    --clean ^
    --onefile ^
    --windowed ^
    --name ImageResizer ^
    --version-file version_info.txt ^
    image_resizer.py

if errorlevel 1 (
    echo ERROR: Build failed.
    pause
    exit /b 1
)

echo Generating SHA256 checksum...

powershell -NoProfile -Command "$ErrorActionPreference='Stop'; $hash=(Get-FileHash '.\dist\ImageResizer.exe' -Algorithm SHA256).Hash.ToLower(); Set-Content -Encoding ascii '.\dist\SHA256SUMS.txt' ($hash + '  ImageResizer.exe')"

if errorlevel 1 (
    echo ERROR: Checksum generation failed.
    pause
    exit /b 1
)

echo ========================================
echo Build completed successfully.
echo Executable: dist\ImageResizer.exe
echo Checksum: dist\SHA256SUMS.txt
echo ========================================

explorer "%~dp0dist"
pause