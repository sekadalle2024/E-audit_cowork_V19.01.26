# Convertir PNG en ICO avec PowerShell (Windows natif)

Add-Type -AssemblyName System.Drawing

$sourcePath = "logo\logo.png"
$targetPath = "build\icon.ico"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host " Conversion PNG vers ICO" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Vérifier que le fichier source existe
if (-not (Test-Path $sourcePath)) {
    Write-Host "ERREUR: $sourcePath introuvable" -ForegroundColor Red
    exit 1
}

Write-Host "Chargement de l'image..." -ForegroundColor Yellow

try {
    # Charger l'image PNG
    $image = [System.Drawing.Image]::FromFile((Resolve-Path $sourcePath))
    
    # Créer une nouvelle bitmap 256x256
    $bitmap = New-Object System.Drawing.Bitmap(256, 256)
    $graphics = [System.Drawing.Graphics]::FromImage($bitmap)
    
    # Dessiner l'image redimensionnée
    $graphics.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
    $graphics.DrawImage($image, 0, 0, 256, 256)
    
    # Créer le fichier ICO
    Write-Host "Creation de l'icone..." -ForegroundColor Yellow
    
    # Sauvegarder comme ICO
    $icon = [System.Drawing.Icon]::FromHandle($bitmap.GetHicon())
    $fileStream = [System.IO.File]::Create($targetPath)
    $icon.Save($fileStream)
    $fileStream.Close()
    
    # Nettoyer
    $graphics.Dispose()
    $bitmap.Dispose()
    $image.Dispose()
    
    Write-Host ""
    Write-Host "OK: Icone creee avec succes!" -ForegroundColor Green
    Write-Host "Emplacement: $targetPath" -ForegroundColor White
    Write-Host ""
    Write-Host "Vous pouvez maintenant lancer:" -ForegroundColor Cyan
    Write-Host "npm run build:win" -ForegroundColor Green
    
} catch {
    Write-Host ""
    Write-Host "ERREUR lors de la conversion:" -ForegroundColor Red
    Write-Host $_.Exception.Message -ForegroundColor Red
    Write-Host ""
    Write-Host "Utilisez une alternative en ligne:" -ForegroundColor Yellow
    Write-Host "- https://convertio.co/fr/png-ico/" -ForegroundColor White
    Write-Host "- https://cloudconvert.com/png-to-ico" -ForegroundColor White
    Write-Host "- https://online-converting.com/image/convert2ico/" -ForegroundColor White
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
