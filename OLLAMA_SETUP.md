# Configuration Ollama

## Vue d'ensemble

Le provider Ollama vous permet d'utiliser des modèles d'IA locaux directement sur votre machine, sans avoir besoin de clés API ou de connexion internet.

## Installation d'Ollama

### Windows

1. Téléchargez Ollama depuis [ollama.com](https://ollama.com/download)
2. Exécutez l'installeur
3. Ollama démarrera automatiquement en arrière-plan

### Vérification de l'installation

Ouvrez un terminal et tapez :
```bash
ollama --version
```

## Installation des modèles

Pour télécharger et installer un modèle :

```bash
# Llama 3 (recommandé)
ollama pull llama3

# Autres modèles populaires
ollama pull llama2
ollama pull mistral
ollama pull codellama
ollama pull phi
ollama pull gemma
ollama pull qwen
ollama pull deepseek-coder
```

## Lister vos modèles installés

```bash
ollama list
```

## Configuration dans Open Claude Cowork

### Fichier .env

```env
# Ollama (modèles locaux)
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_DEFAULT_MODEL=llama3
OLLAMA_MODELS=llama3,llama2,mistral,codellama,phi,gemma,qwen,deepseek-coder
```

### Paramètres

- **OLLAMA_BASE_URL** : URL du serveur Ollama (par défaut : http://localhost:11434)
- **OLLAMA_DEFAULT_MODEL** : Modèle par défaut à utiliser
- **OLLAMA_MODELS** : Liste des modèles disponibles (séparés par des virgules)

## Modèles recommandés

### Pour le chat général
- **Llama 3** : Excellent équilibre performance/qualité
- **Mistral** : Rapide et efficace
- **Phi** : Léger et rapide

### Pour le code
- **Code Llama** : Spécialisé pour la génération de code
- **DeepSeek Coder** : Excellent pour le code
- **Qwen** : Bon pour le code et le raisonnement

### Modèles légers (pour machines moins puissantes)
- **Phi** : ~2GB
- **Gemma** : ~2GB

### Modèles puissants (nécessitent plus de RAM)
- **Llama 3** : ~4GB
- **Mistral** : ~4GB
- **Code Llama** : ~4GB

## Utilisation

1. Assurez-vous qu'Ollama est en cours d'exécution
2. Sélectionnez "Ollama" dans le menu déroulant des providers
3. Choisissez un modèle installé
4. Commencez à chatter !

## Avantages d'Ollama

✅ **Gratuit** : Aucun coût d'API
✅ **Privé** : Vos données restent sur votre machine
✅ **Hors ligne** : Fonctionne sans connexion internet
✅ **Rapide** : Pas de latence réseau
✅ **Illimité** : Pas de rate limiting

## Dépannage

### "Cannot connect to Ollama"

1. Vérifiez qu'Ollama est installé : `ollama --version`
2. Vérifiez qu'Ollama est en cours d'exécution
3. Sur Windows, Ollama devrait démarrer automatiquement
4. Vérifiez l'URL dans `.env` : `OLLAMA_BASE_URL=http://localhost:11434`

### "Model not found"

1. Listez vos modèles : `ollama list`
2. Téléchargez le modèle manquant : `ollama pull llama3`
3. Mettez à jour `OLLAMA_MODELS` dans `.env` avec vos modèles installés

### Performances lentes

- Utilisez un modèle plus léger (Phi, Gemma)
- Fermez les autres applications gourmandes en ressources
- Vérifiez que vous avez assez de RAM disponible

### Erreur de mémoire

- Utilisez un modèle plus petit
- Fermez les autres applications
- Augmentez la RAM de votre machine si possible

## Commandes utiles

```bash
# Lister les modèles installés
ollama list

# Télécharger un modèle
ollama pull <nom-du-modele>

# Supprimer un modèle
ollama rm <nom-du-modele>

# Tester un modèle en ligne de commande
ollama run llama3

# Voir les modèles disponibles
# Visitez https://ollama.com/library
```

## Ressources

- Site officiel : https://ollama.com
- Bibliothèque de modèles : https://ollama.com/library
- Documentation : https://github.com/ollama/ollama
