@echo off
echo ========================================
echo    SISTEMA DE PESAGEM DE VEICULOS
echo         Build Script v1.0
echo ========================================
echo.

echo [1/5] Verificando Python...
python --version
if %errorlevel% neq 0 (
    echo ERRO: Python nao encontrado!
    pause
    exit /b 1
)

echo [2/5] Instalando dependencias...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERRO: Falha ao instalar dependencias!
    pause
    exit /b 1
)

echo [3/5] Instalando PyInstaller...
pip install pyinstaller
if %errorlevel% neq 0 (
    echo ERRO: Falha ao instalar PyInstaller!
    pause
    exit /b 1
)

echo [4/5] Compilando Sistema Principal...
pyinstaller --onefile --windowed --icon=icone1.ico --name="SistemaBalanca" "Sytembalança sem simulador de teste.py"
if %errorlevel% neq 0 (
    echo ERRO: Falha ao compilar sistema principal!
    pause
    exit /b 1
)

echo [5/5] Compilando Sistema Receptor...
pyinstaller --onefile --windowed --icon=icone2.ico --name="ReceptorPeso" "receptor_peso.py"
if %errorlevel% neq 0 (
    echo ERRO: Falha ao compilar receptor!
    pause
    exit /b 1
)

echo.
echo ========================================
echo           BUILD CONCLUIDO!
echo ========================================
echo.
echo Arquivos gerados em: dist/
echo - SistemaBalanca.exe
echo - ReceptorPeso.exe
echo.
echo Pressione qualquer tecla para continuar...
pause > nul