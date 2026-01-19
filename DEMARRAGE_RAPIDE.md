# 🚀 Démarrage Rapide - Backend Python E-audit

## Installation (Une seule fois)

```bash
cd py_backend
setup-conda-env.bat
```

⏱️ Durée: ~5 minutes

## Démarrage du Backend

```bash
cd py_backend
start-backend.bat
```

Le backend sera accessible sur:
- **Local**: http://localhost:5000
- **Documentation**: http://localhost:5000/docs

## Test de l'Installation

Ouvrez dans votre navigateur:
```
file:///[CHEMIN_PROJET]/renderer/backend-example.html
```

Ou testez avec curl:
```bash
curl http://localhost:5000/bash/test
```

## Utilisation dans E-audit

### 1. Importer l'API

```javascript
import backendAPI from './backend-config.js';
```

### 2. Analyser des données

```javascript
const result = await backendAPI.analyzeWithLangGraph(
    file,
    'Analyse complète des données'
);
```

### 3. Exécuter une commande

```javascript
const output = await backendAPI.executeBashCommand('dir');
```

## Endpoints Disponibles

- `POST /langgraph/analyze` - Analyse multi-agents
- `POST /bash/execute` - Exécution de commandes
- `POST /pandas/analyze` - Analyse Pandas
- `POST /etats-financiers/generate` - États financiers
- `POST /echantillonnage/calculate` - Échantillonnage

## Documentation Complète

- `py_backend/README_BACKEND.md` - Guide complet
- `py_backend/INSTALLATION_BACKEND.md` - Installation détaillée
- http://localhost:5000/docs - API interactive

## Support

En cas de problème:
1. Vérifiez que le serveur est démarré
2. Testez la connexion: http://localhost:5000/bash/test
3. Consultez les logs du serveur
