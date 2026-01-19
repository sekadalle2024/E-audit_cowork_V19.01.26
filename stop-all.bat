@echo off
echo ========================================
echo Arret E-audit - Backend + Frontend
echo ========================================
echo.

echo Arret des processus Python...
taskkill /F /FI "WINDOWTITLE eq E-audit Backend Python*" >nul 2>&1
taskkill /F /IM python.exe /FI "WINDOWTITLE eq *main.py*" >nul 2>&1

echo Arret des processus Node.js...
taskkill /F /FI "WINDOWTITLE eq E-audit Server Node.js*" >nul 2>&1
taskkill /F /IM node.exe >nul 2>&1

echo Arret de l'application Electron...
taskkill /F /FI "WINDOWTITLE eq E-audit Application*" >nul 2>&1
taskkill /F /IM electron.exe >nul 2>&1

echo.
echo ========================================
echo ✅ Tous les services sont arretes
echo ========================================
echo.
pause
