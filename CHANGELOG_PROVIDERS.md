# Changelog - Ajout des Providers Google AI et Ollama

## 🎉 Nouveautés

### Providers ajoutés
1. **Google AI Studio** - Avec rotation automatique de 8 clés API
2. **Ollama** - Support des modèles locaux

### Fichiers créés

#### Backend
- `server/providers/google-provider.js` - Provider Google AI avec rotation de clés
- `server/providers/ollama-provider.js` - Provider Ollama pour modèles locaux
- `server/providers/index.js` - Mis à jour pour enregistrer les nouveaux providers

#### Frontend
- `renderer/renderer.js` - Ajout des modèles Google et Ollama
- `renderer/index.html` - Ajout des options Google AI et Ollama dans les menus

#### Configuration
- `.env` - Ajout des variables pour Google AI et Ollama
  - `GOOGLE_API_KEY_1` à `GOOGLE_API_KEY_8`
  - `OLLAMA_BASE_URL`, `OLLAMA_DEFAULT_MODEL`, `OLLAMA_MODELS`

#### Documentation
- `GOOGLE_SETUP.md` - Guide complet Google AI Studio
- `OLLAMA_SETUP.md` - Guide complet Ollama
- `PROVIDERS_GUIDE.md` - Comparaison de tous les providers
- `README_PROVIDERS.md` - Vue d'ensemble des providers
- `CHANGELOG_PROVIDERS.md` - Ce fichier

#### Scripts de test
- `test-google.bat` - Tester la configuration Google AI
- `test-ollama.bat` - Tester la configuration Ollama

## 🔧 Modifications

### Configuration Google AI
- Rotation automatique de 8 clés API
- Gestion intelligente du rate limiting
- Support de Gemini 2.0 Flash, 1.5 Flash, 1.5 Pro

### Configuration Ollama
- Connexion au serveur local (port 11434)
- Support de multiples modèles (Llama 3, Mistral, Code Llama, etc.)
- Gestion de l'historique des conversations
- Streaming en temps réel

## 📊 Statistiques

- **Providers disponibles** : 4 (Claude, Opencode, Google AI, Ollama)
- **Modèles Google** : 3 (Gemini 2.0 Flash, 1.5 Flash, 1.5 Pro)
- **Modèles Ollama** : 8+ configurables
- **Clés API Google** : Jusqu'à 8 avec rotation
- **Fichiers créés** : 9
- **Fichiers modifiés** : 4

## 🚀 Utilisation

### Google AI
```env
GOOGLE_API_KEY_1=AIza...
GOOGLE_API_KEY_2=AIza...
# ... jusqu'à 8 clés
```

### Ollama
```bash
# Installation
ollama pull llama3

# Configuration
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_DEFAULT_MODEL=llama3
```

## ✅ Tests

Pour tester les configurations :
```bash
test-google.bat   # Tester Google AI
test-ollama.bat   # Tester Ollama
start.bat         # Lancer l'application
```

## 📝 Notes

- Les clés Google AI sont déjà configurées dans `.env`
- Ollama nécessite une installation locale
- La rotation des clés Google est automatique
- Les sessions sont maintenues pour tous les providers

## 🔜 Prochaines étapes

Pour utiliser les nouveaux providers :
1. Redémarrez l'application (`start.bat`)
2. Sélectionnez "Google AI" ou "Ollama" dans le menu
3. Choisissez un modèle
4. Commencez à chatter !

## 📚 Documentation

Consultez les guides détaillés :
- [PROVIDERS_GUIDE.md](./PROVIDERS_GUIDE.md) - Comparaison complète
- [GOOGLE_SETUP.md](./GOOGLE_SETUP.md) - Configuration Google
- [OLLAMA_SETUP.md](./OLLAMA_SETUP.md) - Configuration Ollama

---

**Date** : 19 janvier 2026  
**Version** : 1.1.0  
**Auteur** : Kiro AI Assistant
