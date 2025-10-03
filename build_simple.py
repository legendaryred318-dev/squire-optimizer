import PyInstaller.__main__
import os
import shutil


def build_simple():
    print("Building Squire Optimizer (Simple Method)...")

    # Clean previous builds
    for folder in ['dist', 'build', '__pycache__']:
        if os.path.exists(folder):
            shutil.rmtree(folder)

    # Simple PyInstaller command
    PyInstaller.__main__.run([
        'src/main.py',
        '--name=SquireOptimizer',
        '--onefile',
        '--windowed',
        '--add-data=src/core;core',
        '--add-data=assets;assets',
        '--hidden-import=psutil',
        '--hidden-import=PyQt5.QtCore',
        '--hidden-import=PyQt5.QtGui',
        '--hidden-import=PyQt5.QtWidgets',
        '--hidden-import=core.game_detector',
        '--hidden-import=core.benchmark',
        '--clean',
        '--noconfirm',
    ])

    print("Build complete! Check 'dist' folder.")
    print("EXE location: dist/SquireOptimizer.exe")


if __name__ == "__main__":
    build_simple()
