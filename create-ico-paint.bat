@echo off
echo ========================================
echo  Creer une icone avec Paint
echo ========================================
echo.

echo Etapes a suivre :
echo.
echo 1. Paint va s'ouvrir avec votre logo
echo 2. Cliquez sur "Redimensionner"
echo 3. Selectionnez "Pixels"
echo 4. Entrez : 256 x 256
echo 5. Cliquez sur "OK"
echo 6. Fichier ^> Enregistrer sous
echo 7. Type : "Tous les fichiers (*.*)"
echo 8. Nom : icon.ico
echo 9. Emplacement : build\
echo 10. Enregistrer
echo.
echo Appuyez sur une touche pour ouvrir Paint...
pause >nul

REM Ouvrir Paint avec l'image
mspaint.exe logo\logo.png

echo.
echo Une fois termine, appuyez sur une touche...
pause >nul

REM Verifier si l'icone a ete creee
if exist "build\icon.ico" (
    echo.
    echo OK: Icone creee avec succes!
    echo.
    echo Vous pouvez maintenant lancer:
    echo npm run build:win
) else (
    echo.
    echo ATTENTION: Icone non trouvee dans build\icon.ico
    echo Assurez-vous de l'avoir sauvegardee au bon endroit
)

echo.
pause
