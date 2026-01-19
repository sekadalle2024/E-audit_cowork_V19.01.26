@echo off
echo ========================================
echo Demarrage Backend Python E-audit
echo ========================================
echo.

REM Activer l'environnement conda
call conda activate eaudit-backend

if errorlevel 1 (
    echo ERREUR: Environnement 'eaudit-backend' non trouve
    echo Veuillez executer setup-conda-env.bat d'abord
    pause
    exit /b 1
)

echo Backend demarre sur http://0.0.0.0:5000
echo Accessible depuis le reseau local
echo.
echo Appuyez sur Ctrl+C pour arreter le serveur
echo.

REM Démarrer le serveur avec accès réseau
python main.py --host 0.0.0.0 --port 5000

pause
