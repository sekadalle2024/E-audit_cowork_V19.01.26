@echo off
echo ========================================
echo Installation Backend Python E-audit
echo Environnement: Miniconda
echo ========================================
echo.

REM Créer l'environnement conda
echo [1/4] Creation de l'environnement conda 'eaudit-backend'...
call conda create -n eaudit-backend python=3.11 -y

if errorlevel 1 (
    echo ERREUR: Impossible de creer l'environnement conda
    pause
    exit /b 1
)

echo.
echo [2/4] Activation de l'environnement...
call conda activate eaudit-backend

if errorlevel 1 (
    echo ERREUR: Impossible d'activer l'environnement
    pause
    exit /b 1
)

echo.
echo [3/4] Installation des dependances Python...
pip install -r requirements.txt

if errorlevel 1 (
    echo ERREUR: Installation des dependances echouee
    pause
    exit /b 1
)

echo.
echo [4/4] Verification de l'installation...
python -c "import fastapi; import langgraph; import langchain; print('✅ Installation reussie!')"

if errorlevel 1 (
    echo ERREUR: Verification echouee
    pause
    exit /b 1
)

echo.
echo ========================================
echo ✅ Installation terminee avec succes!
echo ========================================
echo.
echo Pour demarrer le serveur:
echo   1. conda activate eaudit-backend
echo   2. cd py_backend
echo   3. python main.py --host 0.0.0.0 --port 5000
echo.
echo Le backend sera accessible sur:
echo   - Local: http://localhost:5000
echo   - Reseau: http://[VOTRE_IP]:5000
echo.
pause
