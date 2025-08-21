@echo off
echo ========================================
echo    CONFIGURACAO GIT - SISTEMA BALANCA
echo ========================================
echo.

echo Inicializando repositorio Git...
git init

echo Adicionando arquivos...
git add .

echo Fazendo primeiro commit...
git commit -m "Primeira versao do Sistema de Pesagem de Veiculos"

echo Conectando ao repositorio remoto...
git remote add origin https://github.com/JoabJhones/Balan-a-local-e-remota-1.0.git

echo Enviando para o GitHub...
git branch -M main
git push -u origin main

echo.
echo ========================================
echo       UPLOAD CONCLUIDO!
echo ========================================
echo.
echo Seu sistema foi enviado para:
echo https://github.com/JoabJhones/Balan-a-local-e-remota-1.0
echo.
pause