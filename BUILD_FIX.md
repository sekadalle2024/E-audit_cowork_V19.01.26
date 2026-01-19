# 🔧 Correction du problème de build

## Problème

```
ERROR: Cannot create symbolic link : Le client ne dispose pas d'un privilège nécessaire
```

## Cause

Windows nécessite des privilèges administrateur pour créer des liens symboliques.

---

## ✅ Solution 1 : Utiliser le script administrateur (Recommandé)

### Étape 1 : Lancer le script

Double-cliquez sur :
```
build-admin.bat
```

### Étape 2 : Autoriser

Cliquez sur **"Oui"** quand Windows demande l'autorisation administrateur.

### Étape 3 : Attendre

Le build se lance automatiquement avec les bons privilèges.

---

## ✅ Solution 2 : PowerShell en administrateur

### Étape 1 : Ouvrir PowerShell en admin

1. Cliquez sur le menu Démarrer
2. Tapez "PowerShell"
3. **Clic droit** sur "Windows PowerShell"
4. Sélectionnez **"Exécuter en tant qu'administrateur"**

### Étape 2 : Aller dans le dossier

```powershell
cd "D:\Open Claude Cowork"
```

### Étape 3 : Lancer le build

```powershell
npm run build:win
```

---

## ✅ Solution 3 : Activer le mode développeur Windows

Cette solution évite de devoir être administrateur.

### Étape 1 : Ouvrir les Paramètres

1. Windows + I
2. Aller dans **"Mise à jour et sécurité"**
3. Cliquer sur **"Pour les développeurs"**

### Étape 2 : Activer le mode développeur

1. Activer **"Mode développeur"**
2. Accepter l'avertissement
3. Redémarrer Windows

### Étape 3 : Relancer le build

```powershell
npm run build:win
```

---

## ✅ Solution 4 : Utiliser un format portable

Si les solutions ci-dessus ne fonctionnent pas, créez une version portable (sans installateur).

### Commande

```powershell
npm run build -- --dir
```

### Résultat

```
dist/win-unpacked/E-audit.exe
```

Vous pouvez zipper ce dossier et le distribuer.

---

## 📊 Comparaison des solutions

| Solution | Avantages | Inconvénients |
|----------|-----------|---------------|
| **Script admin** | Simple, un clic | Nécessite autorisation |
| **PowerShell admin** | Contrôle total | Manuel |
| **Mode développeur** | Permanent | Nécessite redémarrage |
| **Version portable** | Pas d'admin requis | Pas d'installateur |

---

## 🎯 Recommandation

**Pour un build unique** : Utilisez `build-admin.bat`

**Pour des builds fréquents** : Activez le mode développeur Windows

**Pour distribution rapide** : Utilisez la version portable

---

## 📝 Note sur la signature de code

Le problème vient du module `winCodeSign` qui essaie de créer des liens symboliques.

Nous avons déjà désactivé la signature dans `package.json` :

```json
"win": {
  "sign": null,
  "signingHashAlgorithms": []
}
```

Mais Electron Builder télécharge quand même le module. La seule solution est d'avoir les privilèges administrateur.

---

## 🆘 Si rien ne fonctionne

### Alternative : Utiliser un service de build en ligne

**GitHub Actions** (gratuit) :

1. Créez un repository GitHub
2. Uploadez votre code
3. Configurez GitHub Actions
4. Le build se fait automatiquement dans le cloud
5. Téléchargez l'installateur

**Avantages** :
- Pas de problème de permissions
- Build sur toutes les plateformes
- Automatique

---

## ✅ Résumé

**Problème** : Permissions Windows pour liens symboliques  
**Solution rapide** : `build-admin.bat`  
**Solution permanente** : Mode développeur Windows  
**Alternative** : Version portable (`npm run build -- --dir`)

---

**Lancez maintenant** :
```
build-admin.bat
```

Et autorisez l'exécution en tant qu'administrateur !
