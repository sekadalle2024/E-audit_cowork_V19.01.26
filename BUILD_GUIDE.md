# 📦 Guide de Build et Distribution E-audit

## Vue d'ensemble

Ce guide explique comment créer un installateur professionnel pour E-audit, permettant une installation simple chez vos clients.

---

## 🎯 Résultat final

### Windows
- **E-audit-Setup-1.0.0.exe** (~150 MB)
- Installation en un clic
- Icône dans le menu Démarrer
- Désinstallation via Panneau de configuration

### macOS
- **E-audit-1.0.0.dmg** (~150 MB)
- Glisser-déposer dans Applications
- Icône dans le Launchpad

### Linux
- **E-audit-1.0.0.AppImage** (~150 MB)
- Exécutable portable
- Ou .deb / .rpm pour installation système

---

## 🛠️ Installation des outils

### 1. Installer Electron Builder

```bash
npm install --save-dev electron-builder
```

### 2. Installer les dépendances de build (Windows)

```bash
npm install --save-dev electron-builder-squirrel-windows
```

---

## ⚙️ Configuration

### 1. Mettre à jour package.json

Ajoutez la configuration de build dans `package.json` :

```json
{
  "name": "e-audit",
  "version": "1.0.0",
  "description": "E-audit - Assistant IA multi-providers",
  "author": "Votre Nom <email@example.com>",
  "main": "main.js",
  "scripts": {
    "start": "electron .",
    "dev": "NODE_ENV=development electron .",
    "build": "electron-builder",
    "build:win": "electron-builder --win",
    "build:mac": "electron-builder --mac",
    "build:linux": "electron-builder --linux",
    "dist": "electron-builder --win --mac --linux"
  },
  "build": {
    "appId": "com.eaudit.app",
    "productName": "E-audit",
    "copyright": "Copyright © 2026 ${author}",
    "directories": {
      "output": "dist",
      "buildResources": "build"
    },
    "files": [
      "main.js",
      "preload.js",
      "renderer/**/*",
      "server/**/*",
      "logo/**/*",
      "node_modules/**/*",
      "package.json"
    ],
    "extraResources": [
      {
        "from": ".env.example",
        "to": ".env.example"
      }
    ],
    "win": {
      "target": [
        {
          "target": "nsis",
          "arch": ["x64"]
        }
      ],
      "icon": "build/icon.ico",
      "artifactName": "${productName}-Setup-${version}.${ext}"
    },
    "nsis": {
      "oneClick": false,
      "allowToChangeInstallationDirectory": true,
      "createDesktopShortcut": true,
      "createStartMenuShortcut": true,
      "shortcutName": "E-audit",
      "installerIcon": "build/icon.ico",
      "uninstallerIcon": "build/icon.ico",
      "installerHeaderIcon": "build/icon.ico",
      "license": "LICENSE.txt"
    },
    "mac": {
      "target": ["dmg", "zip"],
      "icon": "build/icon.icns",
      "category": "public.app-category.productivity",
      "artifactName": "${productName}-${version}.${ext}"
    },
    "dmg": {
      "title": "E-audit ${version}",
      "icon": "build/icon.icns",
      "contents": [
        {
          "x": 130,
          "y": 220
        },
        {
          "x": 410,
          "y": 220,
          "type": "link",
          "path": "/Applications"
        }
      ]
    },
    "linux": {
      "target": ["AppImage", "deb", "rpm"],
      "icon": "build/icon.png",
      "category": "Office",
      "artifactName": "${productName}-${version}.${ext}"
    }
  }
}
```

### 2. Créer le dossier build

```bash
mkdir build
```

### 3. Ajouter les icônes

Placez vos icônes dans le dossier `build/` :

- **Windows** : `build/icon.ico` (256x256px)
- **macOS** : `build/icon.icns` (512x512px)
- **Linux** : `build/icon.png` (512x512px)

---

## 🎨 Créer les icônes

### À partir de votre logo

#### Windows (.ico)

**Outil en ligne** : https://icoconvert.com/
1. Uploadez `logo/logo.png`
2. Sélectionnez 256x256
3. Téléchargez `icon.ico`
4. Placez dans `build/icon.ico`

**Ou avec ImageMagick** :
```bash
convert logo/logo.png -resize 256x256 build/icon.ico
```

#### macOS (.icns)

**Outil en ligne** : https://cloudconvert.com/png-to-icns
1. Uploadez `logo/logo.png`
2. Convertissez en .icns
3. Téléchargez et placez dans `build/icon.icns`

**Ou avec iconutil (macOS)** :
```bash
mkdir icon.iconset
sips -z 512 512 logo/logo.png --out icon.iconset/icon_512x512.png
iconutil -c icns icon.iconset -o build/icon.icns
```

#### Linux (.png)

```bash
cp logo/logo.png build/icon.png
```

---

## 📄 Créer un fichier LICENSE

Créez `LICENSE.txt` à la racine :

```txt
Licence E-audit

Copyright (c) 2026 [Votre Entreprise]

Tous droits réservés.

Ce logiciel est fourni "tel quel", sans garantie d'aucune sorte.
```

---

## 🚀 Build de l'application

### Build pour Windows (sur Windows)

```bash
npm run build:win
```

**Résultat** : `dist/E-audit-Setup-1.0.0.exe`

### Build pour macOS (sur macOS)

```bash
npm run build:mac
```

**Résultat** : `dist/E-audit-1.0.0.dmg`

### Build pour Linux (sur Linux)

```bash
npm run build:linux
```

**Résultat** : 
- `dist/E-audit-1.0.0.AppImage`
- `dist/E-audit-1.0.0.deb`
- `dist/E-audit-1.0.0.rpm`

### Build pour toutes les plateformes

```bash
npm run dist
```

**Note** : Nécessite les outils de build de chaque plateforme.

---

## 📦 Taille des installateurs

### Estimation

- **Windows** : ~150-200 MB
- **macOS** : ~150-200 MB
- **Linux** : ~150-200 MB

### Contenu

- Application Electron (~100 MB)
- Node.js runtime (~30 MB)
- Dépendances npm (~20-50 MB)
- Votre code (~1 MB)

---

## 🔧 Optimisation de la taille

### 1. Exclure les fichiers inutiles

Dans `package.json` :

```json
"build": {
  "files": [
    "!**/*.md",
    "!**/*.map",
    "!**/test/**",
    "!**/docs/**",
    "!**/.git/**"
  ]
}
```

### 2. Compression

```json
"build": {
  "compression": "maximum",
  "asar": true
}
```

### 3. Exclure les dev dependencies

```bash
npm prune --production
```

---

## 📋 Configuration avancée

### Auto-update

Pour activer les mises à jour automatiques :

```json
"build": {
  "publish": {
    "provider": "github",
    "owner": "votre-username",
    "repo": "e-audit"
  }
}
```

### Signature de code (Windows)

Pour signer votre application :

```json
"win": {
  "certificateFile": "path/to/certificate.pfx",
  "certificatePassword": "password"
}
```

### Notarisation (macOS)

Pour notariser votre app macOS :

```json
"mac": {
  "hardenedRuntime": true,
  "gatekeeperAssess": false,
  "entitlements": "build/entitlements.mac.plist",
  "entitlementsInherit": "build/entitlements.mac.plist"
}
```

---

## 🎯 Distribution

### 1. Tester l'installateur

**Windows** :
```bash
dist/E-audit-Setup-1.0.0.exe
```

**macOS** :
```bash
open dist/E-audit-1.0.0.dmg
```

**Linux** :
```bash
chmod +x dist/E-audit-1.0.0.AppImage
./dist/E-audit-1.0.0.AppImage
```

### 2. Distribuer aux clients

#### Option A : Téléchargement direct

1. Uploadez sur votre serveur web
2. Fournissez le lien de téléchargement
3. Les clients téléchargent et installent

#### Option B : GitHub Releases

1. Créez une release sur GitHub
2. Uploadez les installateurs
3. Les clients téléchargent depuis GitHub

#### Option C : Clé USB

1. Copiez l'installateur sur une clé USB
2. Distribuez physiquement
3. Installation hors ligne

---

## 📝 Instructions d'installation pour les clients

### Windows

1. Téléchargez `E-audit-Setup-1.0.0.exe`
2. Double-cliquez sur le fichier
3. Suivez l'assistant d'installation
4. Choisissez le dossier d'installation
5. Cliquez sur "Installer"
6. Lancez E-audit depuis le menu Démarrer

### macOS

1. Téléchargez `E-audit-1.0.0.dmg`
2. Double-cliquez sur le fichier
3. Glissez E-audit dans Applications
4. Lancez E-audit depuis le Launchpad

### Linux

1. Téléchargez `E-audit-1.0.0.AppImage`
2. Rendez-le exécutable : `chmod +x E-audit-1.0.0.AppImage`
3. Double-cliquez pour lancer
4. Ou installez le .deb/.rpm

---

## 🔐 Configuration post-installation

### Fichier .env

L'installateur ne peut pas inclure le fichier `.env` avec les clés API.

**Solution 1** : Configuration au premier lancement

Créez un écran de configuration dans l'app :
```javascript
// Dans main.js
if (!fs.existsSync('.env')) {
  // Afficher l'écran de configuration
  showConfigurationWindow();
}
```

**Solution 2** : Fichier de configuration externe

```javascript
// Lire depuis %APPDATA%/E-audit/config.json
const configPath = path.join(app.getPath('userData'), 'config.json');
```

**Solution 3** : Assistant de configuration

Incluez un assistant qui demande les clés API au premier lancement.

---

## 🧪 Checklist de build

Avant de distribuer :

- [ ] Version mise à jour dans `package.json`
- [ ] Icônes créées (ico, icns, png)
- [ ] LICENSE.txt créé
- [ ] Tests effectués sur l'installateur
- [ ] Documentation utilisateur incluse
- [ ] Configuration des clés API documentée
- [ ] Build testé sur machine propre
- [ ] Antivirus testé (faux positifs ?)
- [ ] Taille de l'installateur vérifiée

---

## 📊 Comparaison des formats

| Format | Plateforme | Taille | Installation | Avantages |
|--------|-----------|--------|--------------|-----------|
| **NSIS (.exe)** | Windows | ~150 MB | Système | Professionnel, désinstallation |
| **DMG** | macOS | ~150 MB | Glisser-déposer | Simple, natif |
| **AppImage** | Linux | ~150 MB | Portable | Pas d'installation requise |
| **DEB** | Debian/Ubuntu | ~150 MB | Système | Intégration système |
| **RPM** | Fedora/RHEL | ~150 MB | Système | Intégration système |

---

## 🆘 Dépannage

### "electron-builder not found"

```bash
npm install --save-dev electron-builder
```

### "Icon not found"

Vérifiez que les icônes sont dans `build/` :
- `build/icon.ico`
- `build/icon.icns`
- `build/icon.png`

### Build échoue sur Windows

Installez les outils de build Windows :
```bash
npm install --global windows-build-tools
```

### Taille trop grande

1. Activez la compression maximum
2. Excluez les fichiers inutiles
3. Utilisez `asar: true`

---

## 📚 Ressources

- **Electron Builder** : https://www.electron.build/
- **Icônes** : https://www.electron.build/icons
- **Configuration** : https://www.electron.build/configuration/configuration
- **Distribution** : https://www.electron.build/configuration/publish

---

## ✅ Résumé

**Pour créer un installateur** :

1. Installez electron-builder : `npm install --save-dev electron-builder`
2. Configurez `package.json` (voir ci-dessus)
3. Créez les icônes dans `build/`
4. Lancez : `npm run build:win`
5. Distribuez : `dist/E-audit-Setup-1.0.0.exe`

**Résultat** : Un fichier .exe professionnel que vos clients peuvent installer en un clic !

---

**Date** : 19 janvier 2026  
**Version** : 2.4.0 - Build & Distribution  
**Statut** : ✅ Guide complet
