# Script PowerShell pour créer une icône .ico depuis un PNG

Write-Host "========================================" -ForegroundColor Cyan
Write-Host " Creation de l'icone E-audit" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$sourcePng = "logo\logo.png"
$targetIco = "build\icon.ico"

if (-not (Test-Path $sourcePng)) {
    Write-Host "ERREUR: $sourcePng introuvable" -ForegroundColor Red
    exit 1
}

Write-Host "Methode 1: Utilisation d'un service en ligne..." -ForegroundColor Yellow
Write-Host ""
Write-Host "Veuillez suivre ces etapes:" -ForegroundColor White
Write-Host "1. Ouvrez votre navigateur" -ForegroundColor White
Write-Host "2. Allez sur: https://icoconvert.com/" -ForegroundColor Green
Write-Host "3. Uploadez: $sourcePng" -ForegroundColor White
Write-Host "4. Selectionnez: 256x256" -ForegroundColor White
Write-Host "5. Telechargez l'icone" -ForegroundColor White
Write-Host "6. Sauvegardez dans: $targetIco" -ForegroundColor White
Write-Host ""
Write-Host "Appuyez sur une touche quand c'est fait..." -ForegroundColor Yellow
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

if (Test-Path $targetIco) {
    Write-Host ""
    Write-Host "OK: Icone trouvee!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Vous pouvez maintenant lancer:" -ForegroundColor Cyan
    Write-Host "npm run build:win" -ForegroundColor Green
} else {
    Write-Host ""
    Write-Host "ATTENTION: Icone non trouvee dans $targetIco" -ForegroundColor Red
    Write-Host "Assurez-vous de l'avoir sauvegardee au bon endroit" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
