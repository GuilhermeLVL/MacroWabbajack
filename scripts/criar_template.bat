@echo off
title Criador de Template - Nexus Auto Clicker
echo.
echo ===============================================
echo      CRIADOR DE TEMPLATE DO BOTAO
echo ===============================================
echo.
echo Este utilitario ajuda voce a criar um template
echo do botao "Slow Download" do Nexus.
echo.
echo Siga as instrucoes na tela.
echo.
pause
cd /d "%~dp0\.."
python utils\template_creator.py
pause
