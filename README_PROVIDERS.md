# 🚀 Providers Disponibles

Open Claude Cowork supporte maintenant **4 providers d'IA** :

## ✨ Nouveaux Providers Ajoutés

### 🤖 Google AI Studio
- **8 clés API** avec rotation automatique
- Modèles **Gemini 2.0 Flash**, **1.5 Flash**, **1.5 Pro**
- **Gratuit** avec limites généreuses (120 req/min avec 8 clés)
- Configuration : Voir [GOOGLE_SETUP.md](./GOOGLE_SETUP.md)

### 🏠 Ollama (Local)
- Modèles **100% locaux** et **gratuits**
- **Llama 3**, **Mistral**, **Code Llama**, **DeepSeek Coder**, etc.
- Fonctionne **hors ligne**, données **privées**
- Pas de rate limiting
- Configuration : Voir [OLLAMA_SETUP.md](./OLLAMA_SETUP.md)

## 📚 Providers Originaux

### 🎭 Claude (Anthropic)
- Meilleure qualité de réponse
- Support complet des outils MCP/Composio
- Modèles Opus, Sonnet, Haiku 4.5

### 🌐 Opencode
- Accès à plusieurs providers
- Modèles gratuits disponibles
- Un SDK pour tous les modèles

---

## 🎯 Guide Complet

Pour choisir le bon provider et configurer votre environnement, consultez :

👉 **[PROVIDERS_GUIDE.md](./PROVIDERS_GUIDE.md)** - Guide complet de tous les providers

---

## ⚡ Démarrage Rapide

### 1. Configuration

Éditez le fichier `.env` :

```env
# Google AI (gratuit, recommandé pour commencer)
GOOGLE_API_KEY_1=votre-cle-1
GOOGLE_API_KEY_2=votre-cle-2
# ... jusqu'à 8 clés

# Ollama (local, gratuit, privé)
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_DEFAULT_MODEL=llama3
OLLAMA_MODELS=llama3,mistral,codellama

# Claude (meilleure qualité)
ANTHROPIC_API_KEY=sk-ant-...

# Composio (pour les outils)
COMPOSIO_API_KEY=votre-cle-composio
```

### 2. Installation Ollama (optionnel)

```bash
# Télécharger depuis ollama.com/download
# Puis installer un modèle :
ollama pull llama3
```

### 3. Lancer l'application

```bash
# Double-cliquer sur :
start.bat
```

### 4. Utiliser

1. Sélectionnez un provider dans le menu déroulant
2. Choisissez un modèle
3. Commencez à chatter !

---

## 🧪 Tester vos configurations

```bash
# Tester Google AI
test-google.bat

# Tester Ollama
test-ollama.bat
```

---

## 📖 Documentation

- [PROVIDERS_GUIDE.md](./PROVIDERS_GUIDE.md) - Comparaison et guide complet
- [GOOGLE_SETUP.md](./GOOGLE_SETUP.md) - Configuration Google AI Studio
- [OLLAMA_SETUP.md](./OLLAMA_SETUP.md) - Configuration Ollama
- [README.md](./README.md) - Documentation originale du projet

---

## 🎨 Fonctionnalités

✅ **4 providers d'IA** (Claude, Google, Opencode, Ollama)  
✅ **Rotation automatique** des clés API Google  
✅ **Modèles locaux** avec Ollama  
✅ **Sessions persistantes** pour tous les providers  
✅ **Streaming en temps réel**  
✅ **Interface moderne** avec sélection facile  
✅ **Support des outils** (MCP/Composio)  

---

## 💡 Recommandations

**Pour débuter** : Google AI (gratuit, facile)  
**Pour la qualité** : Claude Sonnet 4.5  
**Pour la vie privée** : Ollama (local)  
**Pour le code** : DeepSeek Coder (Ollama) ou Claude  

---

## 🆘 Support

Des questions ? Consultez les guides détaillés ou ouvrez une issue sur GitHub.

Bon coding ! 🚀
