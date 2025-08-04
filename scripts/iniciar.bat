@echo off
title Nexus Auto Clicker - Wabbajack Helper
echo.
echo ===============================================
echo    NEXUS AUTO CLICKER - WABBAJACK HELPER
echo ===============================================
echo.
echo Iniciando interface grafica...
echo.
cd /d "%~dp0\.."
python -c "import sys, os; sys.path.append('src'); from gui import AutoClickerGUI; app = AutoClickerGUI(); app.run()"
pause
