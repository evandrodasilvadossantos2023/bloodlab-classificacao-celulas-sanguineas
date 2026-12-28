; Instalador do BloodLab para Windows - desenvolvido por Evandro Santos
[Setup]
AppName=BloodLab
AppVersion={#Versao}
AppPublisher=Evandro Santos
DefaultDirName={autopf}\BloodLab
DefaultGroupName=BloodLab
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
LicenseFile=..\LICENSE
OutputDir=..\pacote
OutputBaseFilename=BloodLab-Setup-Windows
UninstallDisplayIcon={app}\BloodLab.exe
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Languages]
Name: "pt"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"

[Files]
Source: "..\dist\BloodLab\*"; DestDir: "{app}"; Flags: recursesubdirs

[Icons]
Name: "{group}\BloodLab"; Filename: "{app}\BloodLab.exe"
Name: "{autodesktop}\BloodLab"; Filename: "{app}\BloodLab.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\BloodLab.exe"; Description: "{cm:LaunchProgram,BloodLab}"; Flags: nowait postinstall skipifsilent
