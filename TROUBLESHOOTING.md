# Guide de Dépannage

## ❌ Erreur HTTP 400 avec Google AI

### Symptôme
```
Error: Failed to connect to backend: HTTP error! status: 400
```

### Cause
Le nom du modèle n'est pas valide ou n'existe pas dans l'API Google.

### Solution
✅ **Modèles Gemini valides** :
- `gemini-1.5-flash` (recommandé, par défaut)
- `gemini-1.5-flash-8b` (plus léger)
- `gemini-1.5-pro` (plus puissant)
- `gemini-2.0-flash-exp` (expérimental)

❌ **Modèles qui n'existent PAS** :
- ~~gemini-3-flash~~
- ~~gemini-2.5-flash~~

### Actions
1. Redémarrez l'application
2. Sélectionnez "Google AI"
3. Choisissez **"Gemini 1.5 Flash"** (par défaut)
4. Testez votre requête

---

## ❌ Clé API Composio manquante

### Symptôme
Les outils (Gmail, Slack, etc.) ne fonctionnent pas.

### Solution
✅ Votre clé est maintenant configurée : `ak_RBYYWLiQ1dnBJwXsmHKV`

Redémarrez le serveur backend pour appliquer les changements.

---

## ❌ Erreur "Cannot connect to backend"

### Symptôme
L'interface affiche "Failed to connect to backend".

### Causes possibles
1. Le serveur backend n'est pas démarré
2. Le port 3001 est déjà utilisé
3. Erreur dans la configuration

### Solution
```bash
# 1. Fermez toutes les fenêtres de l'application
# 2. Relancez avec start.bat
start.bat
```

---

## ❌ Rate Limit Google AI

### Symptôme
```
Error: 429 - Quota exceeded
```

### Solution
Le système de rotation des clés devrait gérer cela automatiquement. Si le problème persiste :

1. Vérifiez que vos 8 clés sont valides
2. Attendez quelques minutes
3. Ajoutez plus de clés dans `.env`

---

## ❌ Ollama ne fonctionne pas

### Symptôme
"Cannot connect to Ollama" ou "ollama n'est pas reconnu"

### Solution

#### 1. Ollama n'est pas installé

**Symptôme** :
```
ollama : Le terme «ollama» n'est pas reconnu
```

**Solution** :
1. Téléchargez Ollama : https://ollama.com/download
2. Installez `OllamaSetup.exe`
3. Redémarrez votre terminal
4. Vérifiez : `ollama --version`

**Guide complet** : [INSTALL_OLLAMA.md](./INSTALL_OLLAMA.md)

#### 2. Serveur Ollama non démarré

**Solution** :
```powershell
# Vérifier si le serveur tourne
curl http://localhost:11434/api/tags

# Si erreur, redémarrez Windows
# Ollama démarre automatiquement au démarrage
```

#### 3. Aucun modèle installé

**Solution** :
```powershell
# Lister les modèles
ollama list

# Installer un modèle
ollama pull llama3

# Mettre à jour .env
OLLAMA_MODELS=llama3
```

#### 4. Configuration

**Vérifiez .env** :
```env
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_DEFAULT_MODEL=llama3
OLLAMA_MODELS=llama3,mistral,phi
```

**Scripts disponibles** :
```bash
# Configuration automatique
setup-ollama.bat

# Test
test-ollama.bat
```

---

## ❌ Modèle Ollama non trouvé

### Symptôme
"Model 'xxx' not found"

### Solution
```bash
# Lister vos modèles
ollama list

# Installer le modèle manquant
ollama pull llama3

# Mettre à jour .env avec vos modèles réels
OLLAMA_MODELS=llama3,mistral,codellama
```

---

## ❌ L'application ne démarre pas

### Solution
```bash
# Réinstaller les dépendances
npm install
cd server
npm install
cd ..

# Relancer
start.bat
```

---

## ❌ Les changements ne sont pas pris en compte

### Solution
**IMPORTANT** : Après toute modification de `.env` ou du code :

1. **Fermez complètement** l'application (les 2 fenêtres)
2. **Relancez** avec `start.bat`

Les modifications ne sont pas appliquées à chaud !

---

## ✅ Vérifications rapides

### Tester Google AI
```bash
test-google.bat
```

### Tester Ollama
```bash
test-ollama.bat
```

### Vérifier la configuration
```bash
# Ouvrir .env et vérifier :
# - GOOGLE_API_KEY_1 à 8 sont remplies
# - COMPOSIO_API_KEY = ak_RBYYWLiQ1dnBJwXsmHKV
# - OLLAMA_BASE_URL = http://localhost:11434
```

---

## 📝 Logs utiles

### Voir les logs du backend
Les logs s'affichent dans la fenêtre "Backend Server" qui s'ouvre avec `start.bat`.

Recherchez :
- `[Google]` pour les logs Google AI
- `[Ollama]` pour les logs Ollama
- `[Claude]` pour les logs Claude
- `[CHAT]` pour les logs généraux

### Erreurs courantes dans les logs

**"No API keys configured"**
→ Vérifiez `.env`, les clés doivent être définies

**"Model not found"**
→ Le nom du modèle est incorrect

**"429 - Rate limit"**
→ Trop de requêtes, attendez ou ajoutez des clés

**"Invalid API key"**
→ La clé API est incorrecte ou expirée

---

## 🆘 Besoin d'aide ?

1. Consultez les guides :
   - [PROVIDERS_GUIDE.md](./PROVIDERS_GUIDE.md)
   - [GOOGLE_SETUP.md](./GOOGLE_SETUP.md)
   - [OLLAMA_SETUP.md](./OLLAMA_SETUP.md)

2. Vérifiez les logs dans la fenêtre Backend Server

3. Testez avec les scripts :
   - `test-google.bat`
   - `test-ollama.bat`

4. Redémarrez complètement l'application

---

## 🔄 Checklist de redémarrage

Après toute modification :

- [ ] Fermer la fenêtre Electron
- [ ] Fermer la fenêtre Backend Server
- [ ] Relancer `start.bat`
- [ ] Attendre 5 secondes
- [ ] Tester avec un message simple

---

## ✅ Configuration actuelle validée

- ✅ Clé Composio : `ak_RBYYWLiQ1dnBJwXsmHKV`
- ✅ 8 clés Google AI configurées
- ✅ Modèles Gemini corrigés :
  - gemini-1.5-flash (par défaut)
  - gemini-1.5-flash-8b
  - gemini-1.5-pro
  - gemini-2.0-flash-exp

**Redémarrez l'application pour appliquer ces changements !**
