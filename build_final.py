import os
import shutil
import subprocess
import sys
from pathlib import Path


class MedievalInstallerBuilder:
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.dist_dir = self.project_root / "dist"
        self.build_dir = self.project_root / "build"
        
    def build_complete_package(self):
        print("🏰 Building Squire Optimizer - Professional Edition")
        print("=" * 60)
        
        self.clean_previous_builds()
        self.build_executable()
        self.create_installer()
        self.create_portable_version()
        
        print("🎉 PROFESSIONAL BUILD COMPLETE!")
        self.show_build_summary()
    
    def build_executable(self):
        """Build the main executable with medieval theme"""
        print("⚔️ Building executable...")
        
        cmd = [
            'pyinstaller',
            'src/main.py',
            '--name=SquireOptimizer',
            '--onefile',
            '--windowed',
            '--icon=assets/icon/icon.ico',
            '--add-data=assets;assets',
            '--add-data=src/core;core',
            '--hidden-import=core.game_detector',
            '--hidden-import=core.benchmark',
            '--hidden-import=core.sound_manager',
            '--hidden-import=core.animations',
            '--noconfirm',
            '--clean'
        ]
        
        subprocess.run(cmd, check=True)
        print("✅ Executable built successfully!")
    
    def create_installer(self):
        """Create medieval-themed Windows installer"""
        print("📦 Creating medieval installer...")
        
        # Create installer script with medieval theme
        installer_script = self.create_medieval_installer_script()
        
        script_path = self.project_root / "installer" / "SquireOptimizer.iss"
        script_path.parent.mkdir(exist_ok=True)
        with open(script_path, 'w', encoding='utf-8') as f:
            f.write(installer_script)
        
        # Compile installer
        subprocess.run(['iscc', str(script_path)], check=True)
        print("✅ Installer created successfully!")
    
    def create_medieval_installer_script(self):
        """Create Inno Setup script with medieval theme"""
        return f'''
[Setup]
AppName=Squire Optimizer
AppVersion=1.5.0
AppPublisher=Squire Technologies
AppPublisherURL=https://squireoptimizer.com
AppSupportURL=https://squireoptimizer.com/support
AppUpdatesURL=https://squireoptimizer.com/updates
DefaultDirName={{autopf}}\Squire Optimizer
DefaultGroupName=Squire Optimizer
OutputDir={str(self.dist_dir)}
OutputBaseFilename=SquireOptimizerSetup
SetupIconFile={str(self.project_root / 'assets' / 'icon' / 'icon.ico')}
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
VersionInfoVersion=1.5.0.0
VersionInfoCompany=Squire Technologies
VersionInfoDescription=Medieval System Optimization Tool

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Types]
Name: "full"; Description: "Full installation with medieval theme"
Name: "compact"; Description: "Compact installation"
Name: "custom"; Description: "Custom installation"; Flags: iscustom

[Components]
Name: "main"; Description: "Main Application"; Types: full compact custom; Flags: fixed
Name: "sounds"; Description: "Medieval Sound Effects"; Types: full
Name: "themes"; Description: "Additional Medieval Themes"; Types: full

[Files]
Source: "dist\SquireOptimizer.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "assets\*"; DestDir: "{app}\assets"; Flags: ignoreversion recursesubdirs
Source: "src\core\*"; DestDir: "{app}\core"; Flags: ignoreversion recursesubdirs

[Icons]
Name: "{group}\Squire Optimizer"; Filename: "{app}\SquireOptimizer.exe"
Name: "{group}\Uninstall Squire Optimizer"; Filename: "{uninstallexe}"
Name: "{autodesktop}\Squire Optimizer"; Filename: "{app}\SquireOptimizer.exe"

[Run]
Filename: "{app}\SquireOptimizer.exe"; Description: "Launch Squire Optimizer"; Flags: nowait postinstall skipifsilent

[Messages]
WelcomeLabel2=This will install Squire Optimizer v1.5.0 on your computer.%n%nSquire Optimizer is an advanced system optimization tool with a unique medieval theme, game detection, and performance benchmarking.
'''
    
    def create_portable_version(self):
        """Create portable version"""
        print("💼 Creating portable version...")
        
        portable_dir = self.dist_dir / "SquireOptimizer_Portable"
        portable_dir.mkdir(exist_ok=True)
        
        # Copy files
        shutil.copy2(self.dist_dir / "SquireOptimizer.exe", portable_dir / "SquireOptimizer.exe")
        
        # Create portable readme
        readme = self.create_portable_readme()
        with open(portable_dir / "README.txt", 'w', encoding='utf-8') as f:
            f.write(readme)
        
        print("✅ Portable version created!")
    
    def create_portable_readme(self):
        """Create medieval-themed readme"""
        return '''🏰 Squire Optimizer - Portable Edition
===============================

🎮 Advanced System Optimization with Medieval Theme

FEATURES:
✅ Smart Game Detection
✅ Performance Benchmarking  
✅ Medieval Sound Effects
✅ Achievement System
✅ Real-time Monitoring
✅ Portable - No Installation Required

USAGE:
Simply run SquireOptimizer.exe

SYSTEM REQUIREMENTS:
- Windows 10/11 (64-bit)
- 4GB RAM minimum
- 100MB free space

SUPPORT:
For help, visit: https://squireoptimizer.com/support

🎯 Optimize Your Kingdom... Err, System! ⚔️
'''

    def clean_previous_builds(self):
        """Clean previous builds"""
        for folder in [self.dist_dir, self.build_dir]:
            if folder.exists():
                shutil.rmtree(folder)
        print("🧹 Cleaned previous builds")

    def show_build_summary(self):
        """Show build completion summary"""
        print("\n" + "="*60)
        print("🏆 BUILD SUMMARY")
        print("="*60)
        print(f"📁 Installer: {self.dist_dir / 'SquireOptimizerSetup.exe'}")
        print(f"💼 Portable: {self.dist_dir / 'SquireOptimizer_Portable'}")
        print(f"⚡ Executable: {self.dist_dir / 'SquireOptimizer.exe'}")
        print("\n🎯 Next Steps:")
        print("1. Test the installer on a clean system")
        print("2. Share the portable version with friends")
        print("3. Consider code signing for distribution")
        print("\n⚔️ Your medieval optimizer is ready for battle!")


if __name__ == "__main__":
    builder = MedievalInstallerBuilder()
    builder.build_complete_package()
