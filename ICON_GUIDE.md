# 🎨 Créer l'icône .ico pour Windows

## Problème

```
Error while loading icon from "D:\Open Claude Cowork\build\icon.png": invalid icon file
```

**Cause** : NSIS (l'installateur Windows) nécessite un fichier `.ico`, pas un `.png`.

---

## ✅ Solution : Convertir le PNG en ICO

### Méthode 1 : En ligne (Recommandé - 2 minutes)

#### Étape 1 : Ouvrir le site

Allez sur : **https://icoconvert.com/**

#### Étape 2 : Uploader

1. Cliquez sur "Select images"
2. Sélectionnez `logo\logo.png`
3. Uploadez

#### Étape 3 : Configurer

1. Sélectionnez la taille : **256x256**
2. Cochez "ICO for Windows 7, Windows 8, Vista and XP"

#### Étape 4 : Télécharger

1. Cliquez sur "Convert ICO"
2. Téléchargez le fichier
3. Renommez-le en `icon.ico`
4. Placez-le dans `D:\Open Claude Cowork\build\icon.ico`

#### Étape 5 : Relancer le build

```powershell
npm run build:win
```

---

### Méthode 2 : Avec ImageMagick (Si installé)

```powershell
magick convert logo\logo.png -define icon:auto-resize=256,128,64,48,32,16 build\icon.ico
```

---

### Méthode 3 : Avec GIMP (Gratuit)

1. Téléchargez GIMP : https://www.gimp.org/downloads/
2. Ouvrez `logo\logo.png` dans GIMP
3. Image → Scale Image → 256x256
4. File → Export As
5. Nom : `icon.ico`
6. Emplacement : `D:\Open Claude Cowork\build\`
7. Cliquez sur "Export"

---

### Méthode 4 : Avec Paint.NET (Windows)

1. Téléchargez Paint.NET : https://www.getpaint.net/
2. Installez le plugin ICO : https://www.getpaint.net/doc/latest/InstallPlugins.html
3. Ouvrez `logo\logo.png`
4. Image → Resize → 256x256
5. File → Save As
6. Type : ICO
7. Sauvegardez dans `build\icon.ico`

---

## 📊 Spécifications de l'icône

### Taille recommandée

- **256x256 pixels** (minimum)
- **512x512 pixels** (idéal)

### Format

- **ICO** (Windows Icon)
- Contient plusieurs résolutions : 256, 128, 64, 48, 32, 16

### Transparence

- ✅ Supportée
- Recommandée pour un meilleur rendu

---

## 🔍 Vérifier l'icône

### Vérifier que le fichier existe

```powershell
Test-Path build\icon.ico
```

Devrait retourner : `True`

### Vérifier la taille

```powershell
Get-Item build\icon.ico | Select-Object Name, Length
```

Devrait être > 10 KB

---

## ✅ Checklist

- [ ] Aller sur https://icoconvert.com/
- [ ] Uploader `logo\logo.png`
- [ ] Sélectionner 256x256
- [ ] Télécharger l'icône
- [ ] Sauvegarder dans `build\icon.ico`
- [ ] Vérifier : `Test-Path build\icon.ico`
- [ ] Relancer : `npm run build:win`

---

## 🎯 Résultat attendu

Après avoir créé `build\icon.ico`, le build devrait réussir :

```
• building        target=nsis file=dist\E-audit-Setup-1.0.0.exe
• built in 2m 34s
```

---

## 🆘 Si le problème persiste

### Vérifier le chemin

```powershell
Get-ChildItem build\
```

Devrait afficher `icon.ico`

### Vérifier le format

Ouvrez `build\icon.ico` avec l'Explorateur Windows.
Si l'icône s'affiche correctement, le format est bon.

### Nettoyer et rebuilder

```powershell
Remove-Item -Recurse -Force dist
npm run build:win
```

---

## 📝 Note

Le fichier `build\icon.png` peut rester (pour Linux/macOS), mais Windows nécessite absolument `build\icon.ico`.

---

**Prochaine étape** : Créez l'icône .ico et relancez `npm run build:win` !
