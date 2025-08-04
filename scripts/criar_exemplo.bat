@echo off
title Exemplo de Botao - Nexus Auto Clicker
echo.
echo ===============================================
echo    CRIADOR DE EXEMPLO DE BOTAO
echo ===============================================
echo.
echo Este utilitario cria uma imagem de exemplo
echo do botao para testar o sistema.
echo.
pause
cd /d "%~dp0\.."
python utils\criar_exemplo.py
pause
