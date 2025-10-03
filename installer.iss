; 🏰 Squire Optimizer Installer Script
; Professional installer with medieval theme

[Setup]
AppName=Squire Optimizer
AppVersion=1.0.0
AppPublisher=Squire Technologies
AppPublisherURL=https://github.com/squire-optimizer
AppSupportURL=https://github.com/squire-optimizer/support
AppUpdatesURL=https://github.com/squire-optimizer/releases
DefaultDirName={autopf}\Squire Optimizer
DefaultGroupName=Squire Optimizer
AllowNoIcons=yes
OutputDir=Output
OutputBaseFilename=SquireOptimizerSetup_v1.0.0
SetupIconFile=src\assets\icon.ico
Compression=lzma
SolidCompression=yes
PrivilegesRequired=admin
MinVersion=6.1sp1
ArchitecturesAllowed=x64
ArchitecturesInstallIn64BitMode=x64
WizardStyle=modern
DisableProgramGroupPage=yes
DisableReadyPage=no
DisableFinishedPage=no
UninstallDisplayIcon={app}\SquireOptimizer.exe
UninstallDisplayName=Squire Optimizer
VersionInfoVersion=1.0.0.0
VersionInfoCompany=Squire Technologies
VersionInfoDescription=Squire Optimizer - Medieval Power. Modern Performance.
VersionInfoCopyright=© 2024 Squire Technologies

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked
Name: "quicklaunchicon"; Description: "{cm:CreateQuickLaunchIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked; OnlyBelowVersion: 6.1

[Files]
Source: "dist\SquireOptimizer.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "src\assets\*"; DestDir: "{app}\assets"; Flags: ignoreversion recursesubdirs
Source: "README.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "License"; DestDir: "{app}"; Flags: ignoreversion
Source: "requirements.txt"; DestDir: "{app}"; Flags: ignoreversion
; Note: Don't use "Flags: ignoreversion" on any shared system files

[Icons]
Name: "{group}\Squire Optimizer"; Filename: "{app}\SquireOptimizer.exe"
Name: "{group}\{cm:UninstallProgram,Squire Optimizer}"; Filename: "{uninstallexe}"
Name: "{autodesktop}\Squire Optimizer"; Filename: "{app}\SquireOptimizer.exe"; Tasks: desktopicon
Name: "{userappdata}\Microsoft\Internet Explorer\Quick Launch\Squire Optimizer"; Filename: "{app}\SquireOptimizer.exe"; Tasks: quicklaunchicon

[Run]
Filename: "{app}\SquireOptimizer.exe"; Description: "{cm:LaunchProgram,Squire Optimizer}"; Flags: nowait postinstall skipifsilent

[UninstallDelete]
Type: filesandordirs; Name: "{app}\squire_backups"
Type: filesandordirs; Name: "{app}\logs"

[Code]
// Custom installer code for medieval theme
procedure InitializeWizard();
begin
  WizardForm.Caption := '🏰 Squire Optimizer Setup ⚔️';
end;

function ShouldSkipPage(PageID: Integer): Boolean;
begin
  // Skip the ready page if silent installation
  Result := (PageID = wpReady) and WizardSilent;
end;

function InitializeUninstall(): Boolean;
begin
  Result := True;
  // Add any custom uninstall logic here
end;
