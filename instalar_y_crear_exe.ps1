# Viajes Aventura - instalacion y compilacion automatica en Windows
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot

function Ejecutar-Python {
    & python @args
    if ($LASTEXITCODE -ne 0) { throw "Error en Python (codigo $LASTEXITCODE)." }
}

try {
    if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
        throw 'Python no esta disponible en PATH. Instale Python 3 para Windows.'
    }
    if (-not (Test-Path 'interfaz.py')) { throw 'No se encontro interfaz.py en la carpeta del proyecto.' }
    if (-not (Test-Path 'requirements.txt')) { throw 'No se encontro requirements.txt.' }

    Write-Host '[1/3] Instalando dependencias del proyecto...'
    Ejecutar-Python -m pip install -r requirements.txt

    Write-Host '[2/3] Instalando PyInstaller...'
    Ejecutar-Python -m pip install pyinstaller

    Write-Host '[3/3] Generando ViajesAventura.exe...'
    Ejecutar-Python -m PyInstaller --noconfirm --clean --onefile --windowed --name ViajesAventura --paths . interfaz.py

    $exe = Join-Path $PSScriptRoot 'dist\ViajesAventura.exe'
    if (-not (Test-Path $exe)) { throw 'PyInstaller termino pero no se encontro el ejecutable.' }
    Write-Host "LISTO: $exe" -ForegroundColor Green
    Write-Host 'Abra el ejecutable y compruebe inicio de sesion, roles, reservas y persistencia.'
    Write-Host 'Para registrar administradores, configure VIAJES_ADMIN_HASH en la terminal que ejecutara el EXE.'
}
catch {
    Write-Host "ERROR: $($_.Exception.Message)" -ForegroundColor Red
    exit 1
}
