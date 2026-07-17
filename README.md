v01.0.2



# CARGA_ASIST_CAPACITACION

Aplicación de escritorio en Python para automatizar la carga de inscriptos y asistencia a capacitaciones del Sistema Provincial de Salud (MSP). Utiliza una interfaz gráfica en Tkinter, lectura de planillas Excel con `openpyxl` y automatización web con Playwright reutilizando el navegador Google Chrome del sistema.

## Objetivo

El proyecto permite descentralizar y agilizar las tareas administrativas mediante:
- **Gestión de Inscriptos**: Validación de archivos Excel (hoja oficial y columna obligatoria `DNI`) y carga masiva en la plataforma web interna (SIARHU) mediante el código de capacitación.
- **Gestión de Asistencia**: Carga automatizada por encuentros utilizando columnas dinámicas con formato `ENCUENTRO_<ID>` (valores válidos: `p`, `a` o vacío).
- **Reportes Locales**: Registro de actividad en tiempo real y generación de archivos CSV de control por cada ejecución.

## Estructura del Proyecto

Los archivos fuente principales y recursos que integran el repositorio son:
- `app.py` (Lógica principal y orquestación de la interfaz)
- `theme.py` (Paleta de colores institucionales y estilos visuales)
- `ui_builders.py` (Construcción modular de la interfaz y componentes de pestañas)
- `ASIST_(COD)-MODELO.xlsx` (Planilla Excel modelo oficial requerida por el sistema)
- `configuracion_instalador.iss` (Script de automatización para Inno Setup)

---

## Requisitos de Desarrollo y Compilación

Si necesitás modificar el código fuente o regenerar los binarios, debés preparar el entorno virtual local de la siguiente manera:

```powershell
# 1. Crear y activar el entorno virtual
py -m venv .venv
.\.venv\Scripts\activate

# 2. Actualizar pip e instalar dependencias requeridas
python -m pip install --upgrade pip
pip install pyinstaller playwright openpyxl


v01.0.0

# CARGA_ASIST

Markdown, documentación, y parte del codigo hecha con IA. 

Aplicación de escritorio en Python para automatizar la carga de inscriptos y asistencia a capacitaciones usando interfaz Tkinter, lectura de Excel con `openpyxl` y automatización del navegador con Playwright reutilizando una sesión local de Google Chrome.[cite:720][cite:619]

## Objetivo

El proyecto permite:

- Validar un archivo Excel con hoja oficial y columna obligatoria `DNI`.[cite:619]
- Cargar inscriptos desde el sistema web interno a partir del código de capacitación.[cite:619]
- Cargar asistencia por encuentro utilizando columnas tipo `ENCUENTRO<ID>` con valores `p`, `a` o vacío.[cite:619]
- Generar reportes CSV por cada ejecución en la carpeta `salida`.[cite:619]

## Estructura principal

Los archivos fuente principales del proyecto son:

- `app.py`
- `theme.py`
- `ui_builders.py`
- `config.py`
- `utils.py`
- `excel_utils.py`
- `browser_session.py`
- `inscriptos_service.py`
- `asistencia_service.py`
- `carga_asist.spec`
- `instalador_inno.iss`

La salida de compilación funcional quedó en `dist\CargaCapacitaciones`, que contiene `CargaCapacitaciones.exe` y la carpeta `_internal`, típica del modo `onedir` de PyInstaller.[cite:886][cite:761]

## Requisitos de ejecución

Para usar la aplicación compilada en otra PC no hace falta instalar Python, porque PyInstaller empaqueta la aplicación y sus dependencias dentro del bundle distribuible.[cite:895]

Sí es necesario que la PC tenga Google Chrome instalado, porque la aplicación busca el ejecutable local de Chrome y abre una sesión persistente con Playwright usando ese navegador del sistema.[cite:619]

## Flujo de trabajo seguido

### 1. Limpieza del proyecto

Se detectó mezcla entre compilaciones anteriores, múltiples entornos virtuales y carpetas de salida viejas. La recomendación fue reconstruir desde una carpeta limpia y conservar solamente los archivos fuente vigentes, el `.spec` y el script `.iss`.[cite:720][cite:818]

### 2. Entorno virtual

Se creó un entorno virtual dedicado para evitar contaminación entre versiones y dependencias previas. El flujo base fue crear `.venv`, activarlo y reinstalar dependencias mínimas del proyecto.[cite:755][cite:758]

Comandos utilizados:

```powershell
py -m venv .venv
.\.venv\Scripts\activate
python -m pip install --upgrade pip
pip install pyinstaller playwright openpyxl
```

### 3. Compilación con PyInstaller

La aplicación se compiló usando un archivo `.spec`, aprovechando el modo `onedir`, que genera una carpeta distribuible completa dentro de `dist`.[cite:720][cite:761]

Comando utilizado:

```powershell
pyinstaller --clean --noconfirm carga_asist.spec
```

Antes de recompilar, se limpiaron `build` y `dist`. En PowerShell se usó `Remove-Item -Recurse -Force`, que es la forma correcta de borrar carpetas recursivamente en ese entorno.[cite:823][cite:826]

```powershell
if (Test-Path .\build) { Remove-Item .\build -Recurse -Force }
if (Test-Path .\dist) { Remove-Item .\dist -Recurse -Force }
```

### 4. Problemas con Tkinter y Python 3.13

Durante el empaquetado aparecieron errores vinculados a `_tcl_data` y al runtime hook `pyi_rth__tkinter`. Ese tipo de fallo fue reportado para Windows con Python 3.13 y `venv`, especialmente en apps Tkinter empaquetadas con PyInstaller.[cite:796][cite:848][cite:849]

Aun con ese antecedente, el ejecutable final probado desde `dist\CargaCapacitaciones\CargaCapacitaciones.exe` terminó funcionando correctamente en pruebas reales, incluso copiando la carpeta a otro disco y ejecutando desde allí.[cite:886][cite:843]

### 5. Criterio final de distribución

No se distribuye el archivo `exe` suelto. Se distribuye la carpeta completa generada por PyInstaller en modo `onedir`, ya que el ejecutable depende de archivos auxiliares y subcarpetas que lo acompañan.[cite:867][cite:871]

## Instalador con Inno Setup

El instalador se arma a partir de la carpeta `dist\CargaCapacitaciones`. Inno Setup permite copiar toda la estructura con la sección `[Files]` usando `recursesubdirs` y `createallsubdirs`.[cite:887][cite:888]

Script base recomendado:

```iss
#define MyAppName "Carga de Capacitaciones"
#define MyAppVersion "1.0.0"
#define MyAppPublisher "Tu organismo"
#define MyAppExeName "CargaCapacitaciones.exe"

[Setup]
AppId={{8D3F6F7A-9F2E-4B3C-9C6D-2F1A6B4E1234}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={autopf}\{#MyAppName}
DefaultGroupName={#MyAppName}
DisableProgramGroupPage=yes
OutputDir=output
OutputBaseFilename=Instalador_CargaCapacitaciones
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
ArchitecturesInstallIn64BitMode=x64compatible
PrivilegesRequired=lowest

[Languages]
Name: "spanish"; MessagesFile: "compiler:Languages\Spanish.isl"

[Tasks]
Name: "desktopicon"; Description: "Crear acceso directo en el escritorio"; GroupDescription: "Accesos directos:"

[Files]
Source: "dist\CargaCapacitaciones\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "Abrir {#MyAppName}"; Flags: nowait postinstall skipifsilent
```

Inno Setup compila scripts `.iss` desde su interfaz o con `ISCC.exe` por línea de comandos.[cite:874][cite:875]

## Cómo regenerar el instalador

1. Verificar que `dist\CargaCapacitaciones\CargaCapacitaciones.exe` abra correctamente.
2. Abrir `instalador_inno.iss` en Inno Setup.
3. Confirmar que `[Files]` apunte a `dist\CargaCapacitaciones\*`.[cite:887]
4. Compilar el script desde el botón **Compile** o con:

```powershell
ISCC instalador_inno.iss
```

5. Buscar el instalador generado dentro de `output`, según `OutputDir`.[cite:875]

## Recomendaciones para el repositorio

Conviene versionar el código fuente, el `.spec`, el `.iss`, el `README.md` y los recursos propios del proyecto. No conviene subir el entorno virtual ni las carpetas generadas por compilación, porque son artefactos reproducibles o dependientes del entorno local.[cite:909][cite:921]

### `.gitignore` sugerido

```gitignore
.venv/
__pycache__/
*.pyc
build/
dist/
output/
salida/
perfil_chrome_playwright/
```

## Cómo subir el proyecto a GitHub

### Opción 1: usando Git normal

1. Crear un repositorio nuevo en GitHub sin inicializarlo con README, `.gitignore` ni licencia, para evitar conflictos al subir un proyecto local existente.[cite:909][cite:921]
2. Abrir una terminal en la carpeta del proyecto.
3. Inicializar Git, agregar archivos y hacer el primer commit:

```powershell
git init
git add .
git commit -m "Versión inicial funcional de CARGA_ASIST"
```

4. Cambiar el nombre de la rama principal a `main`:

```powershell
git branch -M main
```

5. Agregar el remoto de GitHub usando la URL copiada desde el repositorio nuevo:

```powershell
git remote add origin https://github.com/TU-USUARIO/TU-REPO.git
```

6. Verificar que el remoto haya quedado bien configurado:

```powershell
git remote -v
```

7. Subir el proyecto:

```powershell
git push -u origin main
```

GitHub documenta exactamente este flujo para agregar código local a un repositorio remoto.[cite:909][cite:919]

### Opción 2: usando GitHub CLI

Si se usa GitHub CLI, se puede crear y subir el repositorio local existente con un flujo guiado o directo mediante `gh repo create --source=. --push`.[cite:909]

Ejemplo:

```powershell
gh repo create --source=. --private --remote=origin --push
```

## Sugerencia de orden para publicar

1. Revisar y completar este `README.md`.
2. Crear `.gitignore`.
3. Confirmar que no se incluyan `dist`, `build`, `.venv` ni carpetas temporales.[cite:921]
4. Hacer el commit inicial.
5. Crear el repo remoto en GitHub.
6. Subir con `git push -u origin main`.[cite:909][cite:919]

## Estado actual

A la fecha, la aplicación compilada funciona desde la carpeta `dist\CargaCapacitaciones`, fue probada copiando esa carpeta a otra ubicación, y quedó pendiente únicamente empaquetarla en un instalador de Inno Setup para distribuirla a otras PCs sin consola ni Python instalado.[cite:886][cite:895]
