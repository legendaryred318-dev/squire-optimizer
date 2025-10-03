# 🏰 Squire Optimizer - Build & Distribution Guide

## 🚀 Quick Start

### Option 1: Automated Build (Recommended)
```bash
# Run the automated build script
build_and_install.bat
```

### Option 2: Manual Build
```bash
# Install dependencies
pip install -r requirements.txt
pip install pyinstaller

# Build the application
python build.py
```

## 📦 Build Outputs

After building, you'll get:

- **`dist/SquireOptimizer.exe`** - Standalone executable (no installation required)
- **`installer.iss`** - Inno Setup installer script
- **`Output/SquireOptimizerSetup_v1.0.0.exe`** - Professional installer (if Inno Setup is installed)

## 🔧 Build System Features

### ✅ Threading Fix Applied
- Fixed `QObject::setParent` threading error
- Game detection now uses Qt's signal system for thread-safe UI updates
- Automatic game optimization with user confirmation

### 🎮 Enhanced Game Detection
- Thread-safe game detection system
- Automatic optimization prompts for detected games
- Support for: Minecraft, Roblox, Valorant, CS2, Fortnite, and more

### 📊 Smart Dashboard
- Real-time system monitoring
- Performance benchmarking
- Auto-detection with optimization suggestions

## 🛠️ Requirements

### Build Requirements
- Python 3.7+
- PyInstaller
- All dependencies from `requirements.txt`

### Optional (for installer)
- Inno Setup 6 (download from https://jrsoftware.org/isinfo.php)

## 📁 Project Structure

```
Squire/
├── src/                    # Source code
│   ├── main.py            # Application entry point
│   ├── gui/               # GUI components
│   ├── core/              # Core functionality
│   └── utils/             # Utilities
├── build.py               # Build script
├── installer.iss          # Inno Setup installer
├── build_and_install.bat  # Automated build script
└── requirements.txt       # Python dependencies
```

## 🎯 Distribution Options

### 1. Standalone Executable
- **File**: `dist/SquireOptimizer.exe`
- **Size**: ~50-80 MB
- **Usage**: Double-click to run (no installation)
- **Best for**: Quick sharing, testing, portable use

### 2. Professional Installer
- **File**: `Output/SquireOptimizerSetup_v1.0.0.exe`
- **Features**: 
  - Desktop shortcuts
  - Start menu integration
  - Uninstaller
  - Admin privileges handling
- **Best for**: End users, professional distribution

## 🔍 Testing Your Build

### 1. Test the Executable
```bash
# Run the built executable
dist/SquireOptimizer.exe
```

### 2. Test Game Detection
1. Start the application
2. Go to "Smart Dashboard" tab
3. Click "Start Auto-Detection"
4. Launch a supported game (Minecraft, Roblox, etc.)
5. Verify the detection popup appears (threading fix)

### 3. Test Optimizations
1. Try each optimization button
2. Verify no threading errors in console
3. Check that UI updates properly

## 🐛 Troubleshooting

### Common Issues

#### "PyInstaller not found"
```bash
pip install pyinstaller
```

#### "Module not found" errors
```bash
pip install -r requirements.txt
```

#### "Permission denied" during build
- Run command prompt as Administrator
- Check antivirus isn't blocking the build

#### Large executable size
- The executable includes Python runtime and all dependencies
- 50-80 MB is normal for PyQt5 applications
- Use `--exclude-module` to remove unused modules

### Threading Issues Fixed
- ✅ `QObject::setParent: Cannot set parent, new parent is in a different thread`
- ✅ Game detection now uses `QTimer.singleShot()` for thread-safe UI updates
- ✅ All UI operations happen in main thread

## 🎮 Game Detection Features

### Supported Games
- Minecraft (javaw.exe, minecraft.exe)
- Roblox (RobloxPlayerBeta.exe)
- Valorant (VALORANT-Win64-Shipping.exe)
- CS2 (cs2.exe, counterstrike2.exe)
- Fortnite (FortniteClient-Win64-Shipping.exe)
- Apex Legends (r5apex.exe)
- Call of Duty (ModernWarfare.exe, cod.exe)
- Overwatch 2 (Overwatch.exe)
- Rainbow Six Siege (RainbowSix.exe)

### Detection Process
1. Background thread monitors running processes
2. When game detected, uses Qt signal system to safely notify UI
3. User gets popup asking to apply optimizations
4. If accepted, game-specific optimizations are applied automatically

## 📈 Performance Features

### Benchmarking
- Quick system scan
- Before/after optimization comparison
- Performance metrics tracking

### Live Monitoring
- Real-time CPU/Memory usage
- System health indicators
- Process monitoring

## 🏆 Next Steps

After successful build:

1. **Test thoroughly** - Run all features, test game detection
2. **Create installer** - Use Inno Setup for professional distribution
3. **Share your app** - Distribute the standalone .exe or installer
4. **Gather feedback** - Test with real users and games

## 🎉 Success!

Your Squire Optimizer is now ready for distribution! The threading issues are fixed, and you have both standalone and installer options.

**Key improvements in this build:**
- ✅ Thread-safe game detection
- ✅ Automatic optimization prompts
- ✅ Professional installer support
- ✅ Comprehensive build system
- ✅ Easy distribution options

Happy optimizing! ⚔️🏰
