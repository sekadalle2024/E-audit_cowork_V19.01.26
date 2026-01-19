@echo off
echo ========================================
echo  Test de configuration Ollama
echo ========================================
echo.

echo [1/3] Verification de l'installation Ollama...
ollama --version
if %errorlevel% neq 0 (
    echo.
    echo ERREUR: Ollama n'est pas installe ou n'est pas dans le PATH
    echo Telechargez Ollama depuis: https://ollama.com/download
    echo.
    pause
    exit /b 1
)

echo.
echo [2/3] Liste des modeles installes:
ollama list

echo.
echo [3/3] Test de connexion au serveur Ollama...
curl -s http://localhost:11434/api/tags >nul 2>&1
if %errorlevel% equ 0 (
    echo OK: Serveur Ollama accessible sur http://localhost:11434
) else (
    echo ATTENTION: Impossible de se connecter au serveur Ollama
    echo Assurez-vous qu'Ollama est en cours d'execution
)

echo.
echo ========================================
echo Configuration dans .env:
echo OLLAMA_BASE_URL=http://localhost:11434
echo OLLAMA_DEFAULT_MODEL=llama3
echo OLLAMA_MODELS=llama3,llama2,mistral,codellama,phi,gemma
echo ========================================
echo.
pause
