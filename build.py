import os
import shutil
import subprocess
import sys
from pathlib import Path

class SquireBuilder:
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.dist_dir = self.project_root / "dist"
        self.build_dir = self.project_root / "build"
        
    def clean_previous_builds(self):
        """Remove previous build artifacts"""
        print("Cleaning previous builds...")
        for directory in [self.dist_dir, self.build_dir]:
            if directory.exists():
                shutil.rmtree(directory)
        print("Clean complete!")

    def install_dependencies(self):
        """Ensure all dependencies are installed"""
        print("Checking dependencies...")
        dependencies = ['psutil', 'PyQt5']
        
        for dep in dependencies:
            try:
                __import__(dep)
                print(f"{dep} is installed")
            except ImportError:
                print(f"Installing {dep}...")
                subprocess.check_call([sys.executable, "-m", "pip", "install", dep])

    def create_spec_file(self) -> Path:
        """Create a custom .spec file for better control"""
        icon_path = self.project_root / 'assets' / 'icon.ico'
        icon_spec = repr(str(icon_path)) if icon_path.exists() else 'None'

        spec_content = f'''
# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['src/main.py'],
    pathex=[{repr(str(self.project_root))}],
    binaries=[],
    datas=[
        ('src/core', 'core'),
        ('assets', 'assets'),
    ],
    hiddenimports=[
        'psutil',
        'PyQt5.QtCore',
        'PyQt5.QtGui', 
        'PyQt5.QtWidgets',
        'core.game_detector',
        'core.benchmark'
    ],
    hookspath=[],
    hooksconfig={{}},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_files, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='SquireOptimizer',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codepage='utf-8',
    icon={icon_spec}
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='SquireOptimizer'
)
'''

        spec_path = self.project_root / 'SquireOptimizer.spec'
        with open(spec_path, 'w', encoding='utf-8') as f:
            f.write(spec_content)
        return spec_path

    def build_with_spec(self) -> bool:
        """Build using the custom spec file"""
        print("Building with custom spec file...")
        spec_file = self.create_spec_file()
        cmd = [
            'pyinstaller',
            '--clean',
            str(spec_file)
        ]
        try:
            subprocess.run(cmd, check=True)
            print("EXE build successful!")
            return True
        except subprocess.CalledProcessError as e:
            print(f"Build failed: {e}")
            return False

    def create_portable_version(self):
        """Create a portable version with all files"""
        print("Creating portable version...")
        
        portable_dir = self.dist_dir / "SquireOptimizer_Portable"
        portable_dir.mkdir(exist_ok=True)
        
        # Copy executable and required files
        exe_source = self.dist_dir / "SquireOptimizer" / "SquireOptimizer.exe"
        exe_dest = portable_dir / "SquireOptimizer.exe"
        if exe_source.exists():
            shutil.copy2(exe_source, exe_dest)
            # Copy core modules
            core_src = self.project_root / 'src' / 'core'
            if core_src.exists():
                core_dest = portable_dir / 'core'
                if core_dest.exists():
                    shutil.rmtree(core_dest)
                shutil.copytree(core_src, core_dest)
            # Copy assets
            assets_src = self.project_root / 'assets'
            if assets_src.exists():
                assets_dest = portable_dir / 'assets'
                if assets_dest.exists():
                    shutil.rmtree(assets_dest)
                shutil.copytree(assets_src, assets_dest)
        
        # Create readme
        readme_content = """Squire Optimizer - Portable Version
===============================

Smart Game Optimization Tool

Simply run SquireOptimizer.exe - no installation required!

If you get module errors, try:
1. Run as Administrator
2. Install Visual C++ Redistributable
3. Ensure Windows is up to date

Features:
 - Auto-game detection
 - Performance benchmarking
 - System optimization
 - Real-time monitoring

Created with love using advanced optimization techniques"""
        
        with open(portable_dir / "README.txt", "w", encoding="utf-8") as f:
            f.write(readme_content)
        
        print("Portable version created!")

    def build(self):
        """Main build process"""
        print("Starting Squire Optimizer Build Process...")
        print("=" * 50)
        
        self.clean_previous_builds()
        self.install_dependencies()
        
        if self.build_with_spec():
            self.create_portable_version()
            print("\nBUILD COMPLETE!")
            print(f"Your EXE is in: {self.dist_dir / 'SquireOptimizer'}")
            print(f"Portable version: {self.dist_dir / 'SquireOptimizer_Portable'}")
            print("\nIMPORTANT NOTES:")
            print(" - If EXE fails, try running as Administrator")
            print(" - First launch might be slow (extracting files)")
            print(" - Antivirus might flag it - add to exceptions if needed")
        else:
            print("\nBuild failed. Check errors above.")

if __name__ == "__main__":
    builder = SquireBuilder()
    builder.build()
