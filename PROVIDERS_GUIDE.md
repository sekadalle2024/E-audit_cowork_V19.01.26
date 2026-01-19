# Guide des Providers

Open Claude Cowork supporte maintenant **4 providers d'IA** différents, chacun avec ses avantages.

## 📋 Comparaison rapide

| Provider | Type | Coût | Vitesse | Qualité | Configuration |
|----------|------|------|---------|---------|---------------|
| **Claude** | Cloud | 💰💰💰 | ⚡⚡⚡ | ⭐⭐⭐⭐⭐ | Clé API Anthropic |
| **Google AI** | Cloud | 💰 | ⚡⚡⚡⚡ | ⭐⭐⭐⭐ | 8 clés API (rotation) |
| **Opencode** | Cloud | 💰 | ⚡⚡⚡ | ⭐⭐⭐⭐ | Clé API Opencode |
| **Ollama** | Local | 🆓 | ⚡⚡ | ⭐⭐⭐ | Installation locale |

---

## 1️⃣ Claude (Anthropic)

### Avantages
- ✅ Meilleure qualité de réponse
- ✅ Excellent pour les tâches complexes
- ✅ Support des outils (MCP/Composio)
- ✅ Sessions persistantes

### Configuration
```env
ANTHROPIC_API_KEY=sk-ant-...
```

### Modèles disponibles
- **Claude Opus 4.5** : Le plus puissant
- **Claude Sonnet 4.5** : Équilibre parfait (recommandé)
- **Claude Haiku 4.5** : Le plus rapide

### Obtenir une clé
👉 [console.anthropic.com](https://console.anthropic.com)

---

## 2️⃣ Google AI Studio

### Avantages
- ✅ **Gratuit** avec limites généreuses
- ✅ **Rotation automatique** de 8 clés API
- ✅ Très rapide
- ✅ Modèles Gemini performants

### Configuration
```env
GOOGLE_API_KEY_1=AIza...
GOOGLE_API_KEY_2=AIza...
GOOGLE_API_KEY_3=AIza...
# ... jusqu'à 8 clés
```

### Modèles disponibles
- **Gemini 2.0 Flash** : Dernière version expérimentale
- **Gemini 1.5 Flash** : Rapide et efficace
- **Gemini 1.5 Pro** : Le plus performant

### Obtenir des clés
👉 [aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)

### Rotation des clés
Le système utilise automatiquement une clé différente à chaque requête pour éviter les limites de rate (15 req/min par clé = 120 req/min avec 8 clés).

📖 Voir [GOOGLE_SETUP.md](./GOOGLE_SETUP.md) pour plus de détails

---

## 3️⃣ Opencode

### Avantages
- ✅ Accès à plusieurs providers (GPT, Claude, Grok, etc.)
- ✅ Modèles gratuits disponibles
- ✅ Un seul SDK pour tous les modèles

### Configuration
```env
OPENCODE_API_KEY=your-key
OPENCODE_HOSTNAME=127.0.0.1
OPENCODE_PORT=4096
```

### Modèles disponibles
- Big Pickle, GPT-5 Nano, GLM-4.7
- Grok Code, MiniMax
- Claude via Opencode

### Obtenir une clé
👉 [opencode.dev](https://opencode.dev)

---

## 4️⃣ Ollama (Local)

### Avantages
- ✅ **100% gratuit**
- ✅ **Privé** : vos données restent locales
- ✅ **Hors ligne** : pas besoin d'internet
- ✅ **Illimité** : pas de rate limiting
- ✅ Pas de clé API nécessaire

### Configuration
```env
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_DEFAULT_MODEL=llama3
OLLAMA_MODELS=llama3,llama2,mistral,codellama,phi,gemma
```

### Modèles disponibles
- **Llama 3** : Excellent équilibre (recommandé)
- **Mistral** : Rapide et efficace
- **Code Llama** : Spécialisé code
- **DeepSeek Coder** : Excellent pour le code
- **Phi** : Léger et rapide
- **Gemma** : Compact et performant

### Installation
1. Télécharger : [ollama.com/download](https://ollama.com/download)
2. Installer un modèle : `ollama pull llama3`
3. Vérifier : `ollama list`

📖 Voir [OLLAMA_SETUP.md](./OLLAMA_SETUP.md) pour plus de détails

---

## 🎯 Quel provider choisir ?

### Pour la meilleure qualité
→ **Claude Sonnet 4.5** (si vous avez le budget)

### Pour un usage gratuit intensif
→ **Google AI** avec rotation de clés (120 req/min)

### Pour la vie privée et l'usage hors ligne
→ **Ollama** avec Llama 3 ou Mistral

### Pour le code
→ **Ollama** avec DeepSeek Coder ou Code Llama
→ **Claude Sonnet 4.5** pour du code complexe

### Pour tester rapidement
→ **Google AI** (gratuit, rapide à configurer)

---

## 🔧 Scripts de test

Testez vos configurations :

```bash
# Tester Google AI
test-google.bat

# Tester Ollama
test-ollama.bat

# Lancer l'application
start.bat
```

---

## 📝 Fichiers de configuration

- `.env` : Configuration des clés API et paramètres
- `GOOGLE_SETUP.md` : Guide détaillé Google AI
- `OLLAMA_SETUP.md` : Guide détaillé Ollama
- `README.md` : Documentation générale du projet

---

## 🆘 Support

### Problèmes de connexion
1. Vérifiez que vos clés API sont valides
2. Redémarrez le serveur backend
3. Consultez les logs dans la console

### Rate limiting
- **Google** : Ajoutez plus de clés API
- **Claude** : Attendez ou upgradez votre plan
- **Ollama** : Pas de limite !

### Performances
- **Cloud** : Dépend de votre connexion internet
- **Ollama** : Dépend de votre RAM/CPU

---

## 🚀 Utilisation

1. Lancez l'application : `start.bat`
2. Sélectionnez un provider dans le menu déroulant
3. Choisissez un modèle
4. Commencez à chatter !

Le système gère automatiquement les sessions, la rotation des clés, et le streaming des réponses.
