[Setup]
AppName=Squire Optimizer
AppVersion=1.5.0
AppVerName=Squire Optimizer v1.5.0
AppPublisher=Squire Technologies
AppPublisherURL=https://squireoptimizer.com
AppSupportURL=https://squireoptimizer.com/support
AppUpdatesURL=https://squireoptimizer.com/updates
DefaultDirName={autopf}\Squire Optimizer
DefaultGroupName=Squire Optimizer
OutputBaseFilename=SquireOptimizerSetup
OutputDir=..\dist
SetupIconFile=..\assets\icon.ico
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
WizardImageFile=..\assets\installer_banner.bmp
WizardSmallImageFile=..\assets\installer_small.bmp
VersionInfoVersion=1.5.0.0
VersionInfoCompany=Squire Technologies
VersionInfoDescription=Advanced System Optimization Tool
VersionInfoCopyright=2024 Squire Technologies
UninstallDisplayName=Squire Optimizer
UninstallDisplayIcon={app}\SquireOptimizer.exe

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[CustomMessages]
english.WelcomeLabel1=Welcome to Squire Optimizer Setup
english.WelcomeLabel2=This will install Squire Optimizer v1.5.0 on your computer.%n%nSquire Optimizer is an advanced system optimization tool with game detection, performance benchmarking, and medieval-themed interface.

[Types]
Name: "full"; Description: "Full installation"
Name: "compact"; Description: "Compact installation"
Name: "custom"; Description: "Custom installation"; Flags: iscustom

[Components]
Name: "main"; Description: "Main Files"; Types: full compact custom; Flags: fixed
Name: "desktop"; Description: "Desktop Shortcut"; Types: full
Name: "startmenu"; Description: "Start Menu Shortcut"; Types: full compact
Name: "autostart"; Description: "Start with Windows"; Types: full

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Components: desktop
Name: "quicklaunchicon"; Description: "{cm:CreateQuickLaunchIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked; Components: startmenu
Name: "autostart"; Description: "Start Squire Optimizer with Windows"; GroupDescription: "Other tasks:"; Components: autostart

[Files]
Source: "..\dist\SquireOptimizer.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\assets\*"; DestDir: "{app}\assets"; Flags: ignoreversion recursesubdirs
Source: "..\src\core\*"; DestDir: "{app}\core"; Flags: ignoreversion recursesubdirs

[Icons]
Name: "{group}\Squire Optimizer"; Filename: "{app}\SquireOptimizer.exe"; WorkingDir: "{app}"; Components: startmenu
Name: "{group}\Uninstall Squire Optimizer"; Filename: "{uninstallexe}"; Components: startmenu
Name: "{autodesktop}\Squire Optimizer"; Filename: "{app}\SquireOptimizer.exe"; Tasks: desktopicon
Name: "{userstartup}\Squire Optimizer"; Filename: "{app}\SquireOptimizer.exe"; Tasks: autostart

[Run]
Filename: "{app}\SquireOptimizer.exe"; Description: "{cm:LaunchProgram,Squire Optimizer}"; Flags: nowait postinstall skipifsilent

[Registry]
Root: HKCU; Subkey: "Software\Squire Technologies\Squire Optimizer"; Flags: uninsdeletekey
Root: HKCU; Subkey: "Software\Squire Technologies\Squire Optimizer"; ValueType: string; ValueName: "InstallPath"; ValueData: "{app}"

[Code]
function InitializeSetup(): Boolean;
begin
  // Check if .NET Framework is installed (if needed)
  // Check Windows version
  if not IsWindowsVersionOrNewer(6, 1) then begin
    MsgBox('Squire Optimizer requires Windows 7 or newer.', mbError, MB_OK);
    Result := False;
  end else begin
    Result := True;
  end;
end;

procedure CurStepChanged(CurStep: TSetupStep);
begin
  if CurStep = ssPostInstall then begin
    // Create initial configuration
    SaveStringToFile(ExpandConstant('{app}\config.ini'), 
      '[Settings]' + #13#10 + 'FirstRun=1', False);
  end;
end;
