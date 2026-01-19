# 📥 Installation E-audit - Guide Client

## Bienvenue !

Ce guide vous aidera à installer E-audit sur votre ordinateur.

---

## 💻 Configuration requise

### Windows
- **Système** : Windows 10 ou 11 (64-bit)
- **RAM** : 4 GB minimum (8 GB recommandé)
- **Espace disque** : 500 MB
- **Connexion internet** : Requise pour l'utilisation

### macOS
- **Système** : macOS 10.15 (Catalina) ou plus récent
- **RAM** : 4 GB minimum (8 GB recommandé)
- **Espace disque** : 500 MB
- **Connexion internet** : Requise pour l'utilisation

### Linux
- **Système** : Ubuntu 20.04+, Fedora 35+, ou équivalent
- **RAM** : 4 GB minimum (8 GB recommandé)
- **Espace disque** : 500 MB
- **Connexion internet** : Requise pour l'utilisation

---

## 📦 Installation Windows

### Étape 1 : Télécharger

Téléchargez le fichier :
```
E-audit-Setup-1.0.0.exe
```

### Étape 2 : Lancer l'installateur

1. Double-cliquez sur `E-audit-Setup-1.0.0.exe`
2. Si Windows affiche un avertissement de sécurité :
   - Cliquez sur "Informations complémentaires"
   - Puis "Exécuter quand même"

### Étape 3 : Suivre l'assistant

1. Choisissez la langue : **Français**
2. Acceptez les termes de la licence
3. Choisissez le dossier d'installation (par défaut : `C:\Program Files\E-audit`)
4. Cochez "Créer un raccourci sur le Bureau"
5. Cliquez sur **"Installer"**

### Étape 4 : Lancer E-audit

1. Cliquez sur **"Terminer"**
2. E-audit se lance automatiquement
3. Ou lancez depuis le menu Démarrer : **E-audit**

---

## 🍎 Installation macOS

### Étape 1 : Télécharger

Téléchargez le fichier :
```
E-audit-1.0.0.dmg
```

### Étape 2 : Ouvrir le DMG

1. Double-cliquez sur `E-audit-1.0.0.dmg`
2. Une fenêtre s'ouvre avec l'icône E-audit

### Étape 3 : Installer

1. Glissez l'icône **E-audit** vers le dossier **Applications**
2. Attendez la fin de la copie
3. Éjectez le DMG

### Étape 4 : Lancer E-audit

1. Ouvrez le **Launchpad**
2. Cliquez sur **E-audit**
3. Si macOS affiche "Application non vérifiée" :
   - Allez dans Préférences Système → Sécurité
   - Cliquez sur "Ouvrir quand même"

---

## 🐧 Installation Linux

### Option A : AppImage (Recommandé)

1. Téléchargez `E-audit-1.0.0.AppImage`
2. Rendez-le exécutable :
   ```bash
   chmod +x E-audit-1.0.0.AppImage
   ```
3. Double-cliquez pour lancer
4. Ou en ligne de commande :
   ```bash
   ./E-audit-1.0.0.AppImage
   ```

### Option B : Package DEB (Debian/Ubuntu)

```bash
sudo dpkg -i E-audit-1.0.0.deb
sudo apt-get install -f
```

### Option C : Package RPM (Fedora/RHEL)

```bash
sudo rpm -i E-audit-1.0.0.rpm
```

---

## ⚙️ Configuration initiale

### Premier lancement

Au premier lancement, E-audit vous demandera de configurer vos clés API.

### Clés API requises

Pour utiliser E-audit, vous aurez besoin de clés API pour les services d'IA :

#### 1. Google AI Studio (Recommandé - Gratuit)

1. Visitez : https://aistudio.google.com/app/apikey
2. Connectez-vous avec votre compte Google
3. Cliquez sur "Create API Key"
4. Copiez la clé (commence par `AIza...`)
5. Collez dans E-audit

#### 2. Synthetic AI (Optionnel)

1. Visitez : https://synthetic.new
2. Créez un compte
3. Obtenez votre clé API
4. Collez dans E-audit

#### 3. Anthropic Claude (Optionnel)

1. Visitez : https://console.anthropic.com
2. Créez un compte
3. Obtenez votre clé API
4. Collez dans E-audit

### Configuration manuelle

Si vous préférez configurer manuellement :

1. Ouvrez le dossier d'installation
2. Créez un fichier `.env`
3. Ajoutez vos clés :

```env
GOOGLE_API_KEY_1=votre-cle-google
SYNTHETIC_API_KEY=votre-cle-synthetic
ANTHROPIC_API_KEY=votre-cle-anthropic
```

---

## 🚀 Utilisation

### Démarrer une conversation

1. Lancez E-audit
2. Sélectionnez un **Provider** (Google AI recommandé)
3. Choisissez un **Modèle** (Gemini 1.5 Flash)
4. Tapez votre message
5. Appuyez sur Entrée ou cliquez sur Envoyer

### Mode vocal

1. Cliquez sur le bouton **🎤 microphone**
2. Autorisez l'accès au microphone
3. Parlez clairement
4. Le texte apparaît automatiquement
5. Envoyez votre message

### Providers disponibles

- **Google AI** : Modèles Gemini (gratuit avec limites)
- **Synthetic** : GPT-4, Claude, DeepSeek, Llama
- **Claude** : Claude Opus, Sonnet, Haiku
- **Ollama** : Modèles locaux (nécessite installation)
- **Opencode** : Multi-providers

---

## 🆘 Dépannage

### L'application ne démarre pas

**Solution** :
1. Vérifiez que vous avez les droits administrateur
2. Désactivez temporairement l'antivirus
3. Réinstallez l'application

### "Erreur de connexion au backend"

**Solution** :
1. Vérifiez votre connexion internet
2. Vérifiez que le port 3001 n'est pas bloqué
3. Redémarrez l'application

### "Clé API invalide"

**Solution** :
1. Vérifiez que votre clé API est correcte
2. Vérifiez qu'elle n'a pas expiré
3. Régénérez une nouvelle clé si nécessaire

### Microphone ne fonctionne pas

**Solution** :
1. Autorisez l'accès au microphone dans les paramètres
2. Vérifiez que votre microphone fonctionne
3. Utilisez Chrome ou Edge pour un meilleur support

---

## 🔄 Mise à jour

### Vérifier les mises à jour

1. Menu → À propos
2. Vérifier les mises à jour
3. Télécharger et installer si disponible

### Mise à jour manuelle

1. Téléchargez la nouvelle version
2. Désinstallez l'ancienne version
3. Installez la nouvelle version
4. Vos paramètres sont conservés

---

## 🗑️ Désinstallation

### Windows

1. Panneau de configuration → Programmes
2. Recherchez "E-audit"
3. Cliquez sur "Désinstaller"
4. Suivez l'assistant

### macOS

1. Ouvrez le dossier Applications
2. Glissez E-audit vers la Corbeille
3. Videz la Corbeille

### Linux

**AppImage** : Supprimez simplement le fichier

**DEB** :
```bash
sudo apt remove e-audit
```

**RPM** :
```bash
sudo rpm -e e-audit
```

---

## 📞 Support

### Besoin d'aide ?

- **Email** : support@eaudit.com
- **Documentation** : https://docs.eaudit.com
- **FAQ** : https://faq.eaudit.com

---

## 📋 Résumé

**Installation** : 5 minutes  
**Configuration** : 5 minutes  
**Prêt à utiliser** : ✅

**Étapes** :
1. Télécharger l'installateur
2. Installer E-audit
3. Configurer les clés API
4. Commencer à utiliser !

---

**Bienvenue dans E-audit !** 🎉

Votre assistant IA multi-providers est prêt à vous aider.
