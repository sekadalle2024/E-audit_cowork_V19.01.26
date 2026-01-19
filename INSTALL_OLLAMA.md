# 📦 Installation Ollama - Guide Complet

## Problème actuel

```
ollama : Le terme «ollama» n'est pas reconnu
```

**Cause** : Ollama n'est pas installé sur votre système Windows.

---

## ✅ Solution : Installation Ollama

### Étape 1 : Télécharger Ollama

1. Visitez : **https://ollama.com/download**
2. Cliquez sur **"Download for Windows"**
3. Téléchargez le fichier `OllamaSetup.exe`

### Étape 2 : Installer Ollama

1. Double-cliquez sur `OllamaSetup.exe`
2. Suivez l'assistant d'installation
3. Ollama s'installera dans : `C:\Users\LEADER\AppData\Local\Programs\Ollama`
4. Ollama démarrera automatiquement en arrière-plan

### Étape 3 : Vérifier l'installation

Ouvrez un **nouveau** terminal PowerShell et tapez :

```powershell
ollama --version
```

Devrait afficher :
```
ollama version is 0.x.x
```

---

## 🚀 Configuration Ollama

### Démarrage automatique

Sur Windows, Ollama démarre **automatiquement** au démarrage du système. Vous n'avez **pas besoin** de lancer `ollama serve` manuellement.

### Vérifier que le serveur tourne

```powershell
# Tester la connexion
curl http://localhost:11434/api/tags
```

Devrait retourner une liste JSON des modèles installés.

---

## 📥 Installation des modèles

### Modèles recommandés

#### 1. Llama 3 (Recommandé pour débuter)
```powershell
ollama pull llama3
```
Taille : ~4.7 GB

#### 2. Mistral (Rapide et efficace)
```powershell
ollama pull mistral
```
Taille : ~4.1 GB

#### 3. Code Llama (Pour le code)
```powershell
ollama pull codellama
```
Taille : ~3.8 GB

#### 4. DeepSeek Coder (Excellent pour le code)
```powershell
ollama pull deepseek-coder
```
Taille : ~3.8 GB

#### 5. Phi (Léger et rapide)
```powershell
ollama pull phi
```
Taille : ~1.6 GB

### Lister les modèles installés

```powershell
ollama list
```

---

## ⚙️ Configuration dans Open Claude Cowork

### Fichier .env

Ollama est déjà configuré dans `.env` :

```env
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_DEFAULT_MODEL=llama3
OLLAMA_MODELS=llama3,llama2,mistral,codellama,phi,gemma,qwen,deepseek-coder
```

### Mettre à jour les modèles

Après avoir installé vos modèles, mettez à jour `OLLAMA_MODELS` avec les modèles réellement installés :

```env
# Exemple si vous avez installé llama3, mistral et phi
OLLAMA_MODELS=llama3,mistral,phi
```

---

## 🧪 Tester Ollama

### Test 1 : Vérifier l'installation

```powershell
ollama --version
```

### Test 2 : Lister les modèles

```powershell
ollama list
```

### Test 3 : Tester un modèle en ligne de commande

```powershell
ollama run llama3
```

Tapez un message, puis `/bye` pour quitter.

### Test 4 : Tester avec le script

```bash
test-ollama.bat
```

---

## 🔧 Configuration avancée (Optionnel)

### Autoriser les connexions externes

Si vous voulez accéder à Ollama depuis d'autres machines :

```powershell
# Définir la variable d'environnement
setx OLLAMA_ORIGINS "*"
```

Puis redémarrez Ollama (redémarrez Windows ou tuez le processus Ollama).

### Changer le port (Optionnel)

Par défaut : `11434`

Pour changer :
```powershell
setx OLLAMA_HOST "0.0.0.0:8080"
```

---

## 📊 Modèles disponibles

Visitez : **https://ollama.com/library**

### Catégories

**Chat général** :
- llama3, llama2, mistral, phi, gemma

**Code** :
- codellama, deepseek-coder, starcoder

**Multimodal** :
- llava (vision + texte)

**Légers** :
- phi (1.6 GB)
- gemma:2b (1.4 GB)

**Puissants** :
- llama3:70b (39 GB)
- mixtral (26 GB)

---

## ❌ Dépannage

### "ollama n'est pas reconnu"

**Solution** :
1. Réinstallez Ollama
2. Redémarrez votre terminal
3. Vérifiez le PATH : `echo $env:PATH`

### "Cannot connect to Ollama"

**Solution** :
1. Vérifiez que le service tourne :
   ```powershell
   Get-Process ollama
   ```
2. Si non, lancez Ollama depuis le menu Démarrer
3. Ou redémarrez Windows

### "Model not found"

**Solution** :
```powershell
# Installer le modèle
ollama pull llama3

# Vérifier
ollama list
```

### Erreur de mémoire

**Solution** :
- Utilisez un modèle plus léger (phi, gemma:2b)
- Fermez les autres applications
- Augmentez la RAM si possible

---

## 🎯 Checklist d'installation

- [ ] Télécharger Ollama depuis ollama.com
- [ ] Installer Ollama
- [ ] Vérifier : `ollama --version`
- [ ] Installer un modèle : `ollama pull llama3`
- [ ] Vérifier : `ollama list`
- [ ] Tester : `ollama run llama3`
- [ ] Mettre à jour `.env` avec vos modèles
- [ ] Tester : `test-ollama.bat`
- [ ] Redémarrer Open Claude Cowork
- [ ] Tester dans l'application

---

## 📝 Résumé

**Avant** :
- ❌ Ollama non installé
- ❌ Commande `ollama` non reconnue

**Après installation** :
- ✅ Ollama installé et démarré automatiquement
- ✅ Modèles téléchargés (llama3, mistral, etc.)
- ✅ Accessible sur http://localhost:11434
- ✅ Utilisable dans Open Claude Cowork

---

## 🚀 Prochaines étapes

1. **Téléchargez Ollama** : https://ollama.com/download
2. **Installez-le**
3. **Installez un modèle** : `ollama pull llama3`
4. **Testez** : `test-ollama.bat`
5. **Utilisez-le** dans Open Claude Cowork !

---

**Note** : Ollama nécessite environ 8 GB de RAM pour les modèles standards. Pour les modèles légers (phi), 4 GB suffisent.
