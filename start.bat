@echo off
echo ========================================
echo  Demarrage de Open Claude Cowork
echo ========================================
echo.

REM Demarrer le serveur backend dans une nouvelle fenetre
echo [1/2] Demarrage du serveur backend...
start "Backend Server" cmd /k "cd server && npm start"

REM Attendre 5 secondes pour que le serveur demarre
echo [2/2] Attente du demarrage du serveur (5 secondes)...
timeout /t 5 /nobreak >nul

REM Demarrer l'application Electron
echo [2/2] Demarrage de l'application Electron...
npm start

echo.
echo ========================================
echo  Application terminee
echo ========================================
pause
