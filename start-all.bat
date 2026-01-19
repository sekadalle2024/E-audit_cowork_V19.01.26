@echo off
echo ========================================
echo Demarrage E-audit - Backend + Frontend
echo ========================================
echo.

REM Vérifier si conda est disponible
conda --version >nul 2>&1
if errorlevel 1 (
    echo ERREUR: Conda non trouve
    echo Veuillez installer Miniconda ou Anaconda
    pause
    exit /b 1
)

REM Vérifier si l'environnement existe
conda env list | find "eaudit-backend" >nul
if errorlevel 1 (
    echo ERREUR: Environnement 'eaudit-backend' non trouve
    echo Veuillez executer: cd py_backend && setup-conda-env.bat
    pause
    exit /b 1
)

echo [1/3] Demarrage du Backend Python...
echo.

REM Démarrer le backend Python dans une nouvelle fenêtre
start "E-audit Backend Python" cmd /k "conda activate eaudit-backend && cd py_backend && python main.py --host 0.0.0.0 --port 5000"

echo Attente du demarrage du backend (10 secondes)...
timeout /t 10 /nobreak >nul

echo.
echo [2/3] Demarrage du Serveur Node.js...
echo.

REM Démarrer le serveur Node.js dans une nouvelle fenêtre
start "E-audit Server Node.js" cmd /k "node server/server.js"

echo Attente du demarrage du serveur (5 secondes)...
timeout /t 5 /nobreak >nul

echo.
echo [3/3] Demarrage de l'Application Electron...
echo.

REM Démarrer l'application Electron
start "E-audit Application" cmd /k "npm start"

echo.
echo ========================================
echo ✅ E-audit demarre avec succes!
echo ========================================
echo.
echo Services demarres:
echo   • Backend Python: http://localhost:5000
echo   • Serveur Node.js: http://localhost:3001
echo   • Application Electron: En cours d'ouverture
echo.
echo Pour arreter tous les services:
echo   1. Fermez les fenetres de terminal
echo   2. Ou appuyez sur Ctrl+C dans chaque fenetre
echo.
echo Documentation Backend: http://localhost:5000/docs
echo.
pause
