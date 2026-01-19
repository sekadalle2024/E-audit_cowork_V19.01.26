@echo off
echo ========================================
echo Installation des outils Web Browser
echo ========================================
echo.

REM Activer l'environnement conda
call conda activate eaudit-backend

echo [1/3] Installation de Playwright...
pip install playwright
playwright install chromium

echo.
echo [2/3] Installation de Selenium...
pip install selenium

echo.
echo [3/3] Installation de requests et httpx...
pip install requests httpx

echo.
echo ========================================
echo ✅ Installation terminee!
echo ========================================
echo.
echo Outils disponibles:
echo   • Playwright (navigation web automatisee)
echo   • Selenium (automatisation navigateur)
echo   • requests (requetes HTTP)
echo   • httpx (requetes HTTP async)
echo.
pause
