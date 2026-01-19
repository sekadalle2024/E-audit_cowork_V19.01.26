# 🚀 Démarrage Rapide Ollama

## Problème actuel

```
ollama : Le terme «ollama» n'est pas reconnu
```

**Ollama n'est pas installé sur votre système.**

---

## ✅ Solution en 3 étapes

### Étape 1 : Télécharger (2 minutes)

1. Ouvrez votre navigateur
2. Allez sur : **https://ollama.com/download**
3. Cliquez sur **"Download for Windows"**
4. Téléchargez `OllamaSetup.exe`

### Étape 2 : Installer (1 minute)

1. Double-cliquez sur `OllamaSetup.exe`
2. Suivez l'installation
3. Ollama démarrera automatiquement

### Étape 3 : Installer un modèle (5-10 minutes)

Ouvrez un **nouveau** terminal PowerShell :

```powershell
# Installer Llama 3 (recommandé)
ollama pull llama3
```

**Attendez le téléchargement** (~4.7 GB)

---

## ✅ Vérification

```powershell
# Vérifier l'installation
ollama --version

# Lister les modèles
ollama list

# Tester
ollama run llama3
```

Tapez "Hello" puis `/bye` pour quitter.

---

## ✅ Configuration dans Open Claude Cowork

### 1. Vérifier .env

Le fichier `.env` contient déjà :

```env
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_DEFAULT_MODEL=llama3
OLLAMA_MODELS=llama3,llama2,mistral,codellama,phi,gemma,qwen,deepseek-coder
```

### 2. Mettre à jour les modèles

Modifiez `OLLAMA_MODELS` avec vos modèles installés :

```env
# Si vous avez seulement installé llama3
OLLAMA_MODELS=llama3
```

### 3. Redémarrer l'application

```bash
start.bat
```

### 4. Tester

1. Provider : **Ollama**
2. Modèle : **Llama 3**
3. Message : "Hello"
4. ✅ Devrait répondre

---

## 🎯 Modèles recommandés

### Pour débuter
→ **llama3** (4.7 GB)
```powershell
ollama pull llama3
```

### Pour le code
→ **deepseek-coder** (3.8 GB)
```powershell
ollama pull deepseek-coder
```

### Pour machine légère
→ **phi** (1.6 GB)
```powershell
ollama pull phi
```

---

## 📊 Comparaison

| Modèle | Taille | Usage | RAM requise |
|--------|--------|-------|-------------|
| **phi** | 1.6 GB | Léger, rapide | 4 GB |
| **mistral** | 4.1 GB | Équilibré | 8 GB |
| **llama3** | 4.7 GB | Recommandé | 8 GB |
| **codellama** | 3.8 GB | Code | 8 GB |
| **deepseek-coder** | 3.8 GB | Code expert | 8 GB |

---

## ❌ Problèmes courants

### "ollama n'est pas reconnu"
→ Ollama n'est pas installé. Suivez l'Étape 1 ci-dessus.

### "Cannot connect to Ollama"
→ Le serveur n'est pas démarré. Redémarrez Windows.

### "Model not found"
→ Le modèle n'est pas installé. Utilisez `ollama pull <modele>`

---

## 🔧 Scripts disponibles

```bash
# Configuration automatique
setup-ollama.bat

# Test de la configuration
test-ollama.bat
```

---

## 📚 Documentation complète

Pour plus de détails : **[INSTALL_OLLAMA.md](./INSTALL_OLLAMA.md)**

---

## ✅ Checklist

- [ ] Télécharger Ollama : https://ollama.com/download
- [ ] Installer Ollama
- [ ] Ouvrir un nouveau terminal
- [ ] Vérifier : `ollama --version`
- [ ] Installer llama3 : `ollama pull llama3`
- [ ] Vérifier : `ollama list`
- [ ] Tester : `ollama run llama3`
- [ ] Mettre à jour `.env`
- [ ] Redémarrer Open Claude Cowork
- [ ] Tester dans l'application

---

## 🎊 Résumé

**Temps total** : ~15 minutes (dont 10 min de téléchargement)

**Étapes** :
1. Télécharger et installer Ollama (3 min)
2. Installer llama3 (10 min)
3. Configurer et tester (2 min)

**Résultat** :
- ✅ Modèles d'IA locaux gratuits
- ✅ Pas de clé API nécessaire
- ✅ Fonctionne hors ligne
- ✅ Données privées

---

**Commencez maintenant** : https://ollama.com/download
