# 🚀 Créer l'installateur E-audit MAINTENANT

## ✅ Configuration terminée !

Tout est prêt pour créer votre installateur.

---

## 📦 Créer l'installateur Windows

### Commande

```powershell
npm run build:win
```

### Temps estimé

- **Première fois** : ~5-10 minutes
- **Builds suivants** : ~2-3 minutes

### Résultat

```
dist/E-audit-Setup-1.0.0.exe  (~150-200 MB)
```

---

## 🎯 Étapes

### 1. Lancer le build

```powershell
npm run build:win
```

### 2. Attendre

Vous verrez :
```
• electron-builder  version=24.13.3
• loaded configuration  file=package.json
• building        target=nsis file=dist\E-audit-Setup-1.0.0.exe
• packaging       platform=win32 arch=x64 electron=39.2.7
• building block map  blockMapFile=dist\E-audit-Setup-1.0.0.exe.blockmap
```

### 3. Terminé !

```
• built in 5m 23s
```

L'installateur est dans : `dist\E-audit-Setup-1.0.0.exe`

---

## 🧪 Tester l'installateur

### 1. Aller dans le dossier dist

```powershell
cd dist
```

### 2. Lancer l'installateur

```powershell
.\E-audit-Setup-1.0.0.exe
```

### 3. Suivre l'assistant

1. Choisir la langue
2. Accepter la licence
3. Choisir le dossier d'installation
4. Installer
5. Lancer E-audit

---

## 📊 Contenu du dossier dist

Après le build, vous aurez :

```
dist/
├── E-audit-Setup-1.0.0.exe           (Installateur)
├── E-audit-Setup-1.0.0.exe.blockmap  (Métadonnées)
├── win-unpacked/                     (Version non empaquetée)
└── builder-debug.yml                 (Logs de debug)
```

**Fichier à distribuer** : `E-audit-Setup-1.0.0.exe`

---

## 🎨 Améliorer l'icône (Optionnel)

### Problème actuel

L'icône est un PNG. Pour un meilleur résultat, créez un fichier .ico.

### Solution

1. Visitez : https://icoconvert.com/
2. Uploadez `logo/logo.png`
3. Sélectionnez 256x256
4. Téléchargez `icon.ico`
5. Placez dans `build/icon.ico`
6. Mettez à jour package.json :
   ```json
   "win": {
     "icon": "build/icon.ico"
   }
   ```
7. Relancez le build

---

## 🔧 Commandes utiles

### Build Windows

```powershell
npm run build:win
```

### Build sans créer l'installateur (test rapide)

```powershell
npm run build -- --dir
```

### Nettoyer le dossier dist

```powershell
Remove-Item -Recurse -Force dist
```

### Rebuild complet

```powershell
Remove-Item -Recurse -Force dist
npm run build:win
```

---

## 📦 Distribution

### Option 1 : Email

Si < 25 MB (impossible ici), sinon utilisez WeTransfer :
- https://wetransfer.com/

### Option 2 : Google Drive / OneDrive

1. Uploadez `E-audit-Setup-1.0.0.exe`
2. Créez un lien de partage
3. Envoyez le lien aux clients

### Option 3 : Serveur web

```bash
# Upload sur votre serveur
scp dist/E-audit-Setup-1.0.0.exe user@server:/var/www/downloads/
```

### Option 4 : GitHub Releases

1. Créez une release sur GitHub
2. Uploadez l'installateur
3. Les clients téléchargent depuis GitHub

---

## 📝 Instructions pour les clients

Envoyez ce message avec l'installateur :

```
Bonjour,

Voici l'installateur d'E-audit.

Installation :
1. Téléchargez E-audit-Setup-1.0.0.exe
2. Double-cliquez sur le fichier
3. Suivez l'assistant d'installation
4. Lancez E-audit depuis le menu Démarrer

Configuration :
Au premier lancement, vous devrez configurer vos clés API.
Consultez le guide INSTALLATION_CLIENT.md pour plus de détails.

Support :
En cas de problème, contactez-nous à support@eaudit.com

Cordialement,
L'équipe E-audit
```

---

## ❌ Dépannage

### "electron-builder not found"

```powershell
npm install --save-dev electron-builder@24.13.3
```

### "Icon not found"

Vérifiez que `build/icon.png` existe :
```powershell
Test-Path build\icon.png
```

### Build échoue

1. Nettoyez :
   ```powershell
   Remove-Item -Recurse -Force dist
   Remove-Item -Recurse -Force node_modules
   ```

2. Réinstallez :
   ```powershell
   npm install
   ```

3. Relancez :
   ```powershell
   npm run build:win
   ```

### Taille trop grande

C'est normal ! L'installateur contient :
- Electron (~100 MB)
- Node.js (~30 MB)
- Vos dépendances (~20-50 MB)
- Votre code (~1 MB)

**Total** : ~150-200 MB

---

## 🎯 Checklist finale

Avant de distribuer :

- [ ] Build réussi
- [ ] Installateur testé sur votre machine
- [ ] Installateur testé sur une machine propre
- [ ] Icône correcte
- [ ] Version correcte (1.0.0)
- [ ] Licence incluse
- [ ] Documentation client préparée
- [ ] Instructions d'installation rédigées
- [ ] Support configuré

---

## ✅ Résumé

**Configuration** : ✅ Terminée  
**Electron Builder** : ✅ Installé  
**Icônes** : ✅ Créées  
**LICENSE.txt** : ✅ Créé  
**package.json** : ✅ Configuré  

**Prêt à builder** : ✅

---

## 🚀 LANCEZ LE BUILD MAINTENANT !

```powershell
npm run build:win
```

Attendez 5-10 minutes, et vous aurez votre installateur professionnel ! 🎉

---

**Date** : 19 janvier 2026  
**Version** : 1.0.0  
**Statut** : ✅ Prêt à builder
