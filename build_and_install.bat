@echo off
echo 🏰 Squire Optimizer Build & Install Script ⚔️
echo ================================================

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python not found! Please install Python first.
    pause
    exit /b 1
)

echo ✅ Python found

REM Install/upgrade PyInstaller
echo 📦 Installing/upgrading PyInstaller...
pip install --upgrade pyinstaller

REM Install required dependencies
echo 📦 Installing dependencies...
pip install -r requirements.txt

REM Run the build script
echo 🔨 Building Squire Optimizer...
python build.py

REM Check if build was successful
if exist "dist\SquireOptimizer.exe" (
    echo.
    echo ✅ Build successful!
    echo 📦 Executable created: dist\SquireOptimizer.exe
    
    REM Ask if user wants to test the executable
    set /p test="🚀 Test the executable now? (y/n): "
    if /i "%test%"=="y" (
        echo 🎮 Launching Squire Optimizer...
        start "" "dist\SquireOptimizer.exe"
    )
    
    REM Ask about creating installer
    echo.
    set /p installer="📦 Create installer with Inno Setup? (y/n): "
    if /i "%installer%"=="y" (
        echo 🔧 Looking for Inno Setup...
        if exist "C:\Program Files (x86)\Inno Setup 6\ISCC.exe" (
            echo ✅ Found Inno Setup, creating installer...
            "C:\Program Files (x86)\Inno Setup 6\ISCC.exe" installer.iss
            if exist "Output\SquireOptimizerSetup_v1.0.0.exe" (
                echo ✅ Installer created: Output\SquireOptimizerSetup_v1.0.0.exe
            )
        ) else if exist "C:\Program Files\Inno Setup 6\ISCC.exe" (
            echo ✅ Found Inno Setup, creating installer...
            "C:\Program Files\Inno Setup 6\ISCC.exe" installer.iss
            if exist "Output\SquireOptimizerSetup_v1.0.0.exe" (
                echo ✅ Installer created: Output\SquireOptimizerSetup_v1.0.0.exe
            )
        ) else (
            echo ⚠️ Inno Setup not found. Installer script created: installer.iss
            echo    Install Inno Setup from: https://jrsoftware.org/isinfo.php
        )
    )
    
    echo.
    echo 🎉 Build process complete!
    echo 📁 Files created:
    echo    • dist\SquireOptimizer.exe - Standalone executable
    echo    • installer.iss - Inno Setup installer script
    if exist "Output\SquireOptimizerSetup_v1.0.0.exe" (
        echo    • Output\SquireOptimizerSetup_v1.0.0.exe - Professional installer
    )
    
) else (
    echo ❌ Build failed! Check the errors above.
)

echo.
echo Press any key to exit...
pause >nul
