@echo off
echo ========================================
echo  Build E-audit (Mode Administrateur)
echo ========================================
echo.

REM Verifier si on est administrateur
net session >nul 2>&1
if %errorlevel% == 0 (
    echo Mode administrateur: OK
    echo.
    echo Lancement du build...
    echo.
    call npm run build:win
) else (
    echo ATTENTION: Ce script necessite les droits administrateur
    echo.
    echo Relancement en mode administrateur...
    echo.
    powershell -Command "Start-Process cmd -ArgumentList '/c cd /d %CD% && npm run build:win && pause' -Verb RunAs"
)

pause
