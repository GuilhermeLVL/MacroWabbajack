@echo off
title Instalar Dependencias - Nexus Auto Clicker
echo.
echo ===============================================
echo    INSTALACAO DAS DEPENDENCIAS
echo ===============================================
echo.
echo Instalando pacotes Python necessarios...
echo.
cd /d "%~dp0\.."
pip install -r requirements.txt
echo.
echo ===============================================
echo    INSTALACAO CONCLUIDA!
echo ===============================================
echo.
echo Para usar o programa:
echo 1. Execute "scripts\iniciar.bat" para abrir a interface
echo 2. Ou execute "scripts\criar_template.bat" para criar templates
echo.
pause
