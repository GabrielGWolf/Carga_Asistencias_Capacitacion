; --- CONFIGURACIÓN DE VARIABLES GENERALES ---
#define MyAppName "Carga Asistencias DGRHS"
#define MyAppVersion "1.0.2"
#define MyAppPublisher "DGRHS - Sistema Provincial de Salud"
#define MyAppExeName "CargaAsistenciasDGRHS.exe"

[Setup]
AppId={{8D3F6F7A-9F2E-4B3C-9C6D-2F1A6B4E1234}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}

; --- CAMBIO CLAVE PARA HACERLO LIBRE ---
; Sugerimos una ruta genérica en C:\ pero dejamos que el usuario elija
DefaultDirName=C:\{#MyAppName}
; OBLIGAMOS a Inno Setup a mostrar la pantalla para elegir la carpeta/unidad
DisableDirPage=no
DisableProgramGroupPage=yes

; --- COMPRESIÓN Y SALIDA OPTIMIZADA ---
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
ArchitecturesInstallIn64BitMode=x64compatible
; Permitimos que corra sin pedir contraseña de administrador del sistema
PrivilegesRequired=lowest

[Languages]
Name: "spanish"; MessagesFile: "compiler:Languages\Spanish.isl"

[Tasks]
Name: "desktopicon"; Description: "Crear acceso directo en el escritorio"; GroupDescription: "Accesos directos:"

[Files]
Source: "E:\CARGA_ASIST\dist\CargaAsistenciasDGRHS\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "E:\CARGA_ASIST\dist\CargaAsistenciasDGRHS\{#MyAppExeName}"; DestDir: "{app}"; Flags: ignoreversion
; --- AQUÍ AGREGAMOS TU EXCEL MODELO ---
Source: "E:\CARGA_ASIST\ASIST_(COD)-MODELO.xlsx"; DestDir: "{app}\Plantilla Modelo"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "Abrir {#MyAppName}"; Flags: nowait postinstall skipifsilent