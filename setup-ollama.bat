@echo off
echo ========================================
echo  Configuration Ollama pour Windows
echo ========================================
echo.

REM Verifier si Ollama est installe
echo [1/4] Verification de l'installation Ollama...
ollama --version >nul 2>&1
if %errorlevel% equ 0 (
    echo OK: Ollama est installe
    ollama --version
) else (
    echo.
    echo ERREUR: Ollama n'est pas installe
    echo.
    echo Pour installer Ollama :
    echo 1. Visitez : https://ollama.com/download
    echo 2. Telechargez "Download for Windows"
    echo 3. Installez OllamaSetup.exe
    echo 4. Relancez ce script
    echo.
    pause
    exit /b 1
)

echo.
echo [2/4] Verification du serveur Ollama...
curl -s http://localhost:11434/api/tags >nul 2>&1
if %errorlevel% equ 0 (
    echo OK: Serveur Ollama accessible sur http://localhost:11434
) else (
    echo ATTENTION: Serveur Ollama non accessible
    echo Le serveur devrait demarrer automatiquement
    echo Si ce n'est pas le cas, redemarrez Windows
)

echo.
echo [3/4] Liste des modeles installes:
ollama list

echo.
echo [4/4] Recommandations d'installation:
echo.
echo Modeles recommandes (choisissez-en au moins un) :
echo.
echo   ollama pull llama3          (4.7 GB - Recommande)
echo   ollama pull mistral         (4.1 GB - Rapide)
echo   ollama pull phi             (1.6 GB - Leger)
echo   ollama pull codellama       (3.8 GB - Pour le code)
echo   ollama pull deepseek-coder  (3.8 GB - Excellent code)
echo.

set /p install="Voulez-vous installer llama3 maintenant ? (o/n): "
if /i "%install%"=="o" (
    echo.
    echo Installation de llama3 en cours...
    ollama pull llama3
    echo.
    echo Installation terminee !
)

echo.
echo ========================================
echo Configuration terminee !
echo ========================================
echo.
echo Prochaines etapes :
echo 1. Verifiez vos modeles : ollama list
echo 2. Testez : test-ollama.bat
echo 3. Mettez a jour OLLAMA_MODELS dans .env
echo 4. Redemarrez Open Claude Cowork
echo.
pause
