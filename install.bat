@echo off
echo ========================================
echo    SISTEMA DE PESAGEM DE VEICULOS
echo       Instalador Automatico v1.0
echo ========================================
echo.

echo Verificando Python...
python --version > nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo ERRO: Python nao foi encontrado no sistema!
    echo.
    echo Por favor, instale o Python 3.8 ou superior:
    echo https://www.python.org/downloads/
    echo.
    echo Certifique-se de marcar "Add Python to PATH" durante a instalacao.
    echo.
    pause
    exit /b 1
)

echo Python encontrado!
python --version

echo.
echo Verificando pip...
pip --version > nul 2>&1
if %errorlevel% neq 0 (
    echo ERRO: pip nao encontrado!
    pause
    exit /b 1
)

echo pip encontrado!

echo.
echo ========================================
echo      INSTALANDO DEPENDENCIAS...
echo ========================================
echo.

echo Instalando CustomTkinter...
pip install customtkinter>=5.2.0
if %errorlevel% neq 0 (
    echo ERRO: Falha ao instalar CustomTkinter!
    pause
    exit /b 1
)

echo Instalando PySerial...
pip install pyserial>=3.5
if %errorlevel% neq 0 (
    echo ERRO: Falha ao instalar PySerial!
    pause
    exit /b 1
)

echo Instalando PyWin32...
pip install pywin32>=306
if %errorlevel% neq 0 (
    echo ERRO: Falha ao instalar PyWin32!
    pause
    exit /b 1
)

echo.
echo ========================================
echo       INSTALACAO CONCLUIDA!
echo ========================================
echo.
echo Todas as dependencias foram instaladas com sucesso!
echo.
echo Para executar o sistema:
echo.
echo 1. Sistema Principal:
echo    python "Sytembalança sem simulador de teste.py"
echo.
echo 2. Sistema Receptor:
echo    python "receptor_peso.py"
echo.
echo 3. Simulador (para testes):
echo    python "simulador_balanca.py"
echo.
echo ========================================
echo.
echo Pressione qualquer tecla para sair...
pause > nul