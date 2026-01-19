@echo off
echo ========================================
echo  Configuration Build E-audit
echo ========================================
echo.

echo [1/5] Installation d'Electron Builder...
call npm install --save-dev electron-builder
if %errorlevel% neq 0 (
    echo ERREUR: Installation d'Electron Builder echouee
    pause
    exit /b 1
)

echo.
echo [2/5] Creation du dossier build...
if not exist "build" mkdir build

echo.
echo [3/5] Verification des icones...
if not exist "build\icon.ico" (
    echo ATTENTION: build\icon.ico manquant
    echo Creez une icone 256x256 depuis logo\logo.png
    echo Utilisez: https://icoconvert.com/
)

if not exist "build\icon.png" (
    echo Copie du logo en PNG...
    copy logo\logo.png build\icon.png
)

echo.
echo [4/5] Creation du fichier LICENSE.txt...
if not exist "LICENSE.txt" (
    echo Licence E-audit > LICENSE.txt
    echo. >> LICENSE.txt
    echo Copyright (c) 2026 [Votre Entreprise] >> LICENSE.txt
    echo. >> LICENSE.txt
    echo Tous droits reserves. >> LICENSE.txt
    echo. >> LICENSE.txt
    echo Ce logiciel est fourni "tel quel", sans garantie d'aucune sorte. >> LICENSE.txt
)

echo.
echo [5/5] Mise a jour de package.json...
echo.
echo IMPORTANT: Copiez la configuration de build depuis package.build.json
echo vers votre package.json (section "build")
echo.

echo ========================================
echo Configuration terminee !
echo ========================================
echo.
echo Prochaines etapes :
echo.
echo 1. Creez les icones :
echo    - build\icon.ico (Windows, 256x256)
echo    - build\icon.icns (macOS, 512x512)
echo    - build\icon.png (Linux, 512x512)
echo.
echo 2. Mettez a jour package.json avec la config de build
echo    (voir package.build.json)
echo.
echo 3. Lancez le build :
echo    npm run build:win
echo.
echo 4. L'installateur sera dans dist\E-audit-Setup-1.0.0.exe
echo.
pause
