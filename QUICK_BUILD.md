# 🚀 Build Rapide E-audit

## En 5 étapes

### 1. Installer Electron Builder

```bash
npm install --save-dev electron-builder
```

### 2. Créer les icônes

**Windows** : Convertissez `logo/logo.png` en `build/icon.ico` (256x256)  
👉 Utilisez : https://icoconvert.com/

**macOS** : Convertissez en `build/icon.icns` (512x512)  
👉 Utilisez : https://cloudconvert.com/png-to-icns

**Linux** : Copiez simplement
```bash
mkdir build
copy logo\logo.png build\icon.png
```

### 3. Ajouter la configuration build

Copiez la section `"build"` de `package.build.json` dans votre `package.json`.

Ou remplacez complètement votre `package.json` par `package.build.json`.

### 4. Créer LICENSE.txt

```txt
Licence E-audit

Copyright (c) 2026 [Votre Entreprise]

Tous droits réservés.
```

### 5. Builder !

```bash
npm run build:win
```

**Résultat** : `dist/E-audit-Setup-1.0.0.exe` (~150 MB)

---

## 📦 Distribuer

### Envoyez le fichier .exe à vos clients

Ils double-cliquent et installent comme n'importe quel logiciel Windows !

---

## ⚡ Script automatique

Ou utilisez le script automatique :

```bash
setup-build.bat
```

Puis :

```bash
npm run build:win
```

---

## 📊 Taille

- **Installateur** : ~150-200 MB
- **Application installée** : ~200-250 MB

---

## ✅ Checklist

- [ ] Electron Builder installé
- [ ] Icônes créées dans `build/`
- [ ] Configuration build dans package.json
- [ ] LICENSE.txt créé
- [ ] Build lancé : `npm run build:win`
- [ ] Installateur testé
- [ ] Prêt à distribuer !

---

## 🎯 Commandes utiles

```bash
# Build Windows
npm run build:win

# Build macOS (sur Mac)
npm run build:mac

# Build Linux (sur Linux)
npm run build:linux

# Build tout (nécessite toutes les plateformes)
npm run dist

# Test sans créer l'installateur
npm run pack
```

---

## 📝 Résultat

```
dist/
├── E-audit-Setup-1.0.0.exe        (Windows)
├── E-audit-1.0.0.dmg              (macOS)
├── E-audit-1.0.0.AppImage         (Linux)
├── E-audit-1.0.0.deb              (Debian/Ubuntu)
└── E-audit-1.0.0.rpm              (Fedora/RHEL)
```

---

**Temps total** : ~10-15 minutes  
**Résultat** : Installateur professionnel prêt à distribuer !
