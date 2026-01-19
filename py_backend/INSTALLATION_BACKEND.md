# Installation Backend Python E-audit

## Prérequis

- **Miniconda** ou **Anaconda** installé
- Python 3.11 (sera installé automatiquement via conda)
- Accès réseau pour télécharger les packages

## Installation Rapide

### 1. Installation de l'environnement

Exécutez le script d'installation:

```bash
cd py_backend
setup-conda-env.bat
```

Ce script va:
- Créer un environnement conda `eaudit-backend` avec Python 3.11
- Installer toutes les dépendances (FastAPI, LangGraph, LangChain, Pandas, etc.)
- Vérifier l'installation

### 2. Démarrage du serveur

```bash
start-backend.bat
```

Le backend sera accessible sur:
- **Local**: http://localhost:5000
- **Réseau**: http://[VOTRE_IP]:5000

## Installation Manuelle

Si vous préférez installer manuellement:

```bash
# Créer l'environnement
conda create -n eaudit-backend python=3.11 -y

# Activer l'environnement
conda activate eaudit-backend

# Installer les dépendances
cd py_backend
pip install -r requirements.txt

# Démarrer le serveur
python main.py --host 0.0.0.0 --port 5000
```

## Configuration

### Variables d'environnement

Créez un fichier `.env` dans le dossier `py_backend`:

```env
# Google AI Studio (Gemini)
GOOGLE_API_KEY=votre_cle_api_google

# OpenAI (optionnel)
OPENAI_API_KEY=votre_cle_api_openai

# Neo4j (optionnel - pour LightRAG)
NEO4J_URI=neo4j://localhost:7687
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=password
```

### Accès depuis le réseau local

Le serveur est configuré pour accepter les connexions depuis le réseau local (`--host 0.0.0.0`).

Pour trouver votre IP locale:

**Windows:**
```bash
ipconfig
```
Cherchez "Adresse IPv4" dans la section de votre carte réseau active.

**Linux/Mac:**
```bash
ifconfig
# ou
ip addr show
```

Les clients externes peuvent alors accéder au backend via:
```
http://[VOTRE_IP]:5000
```

## Fonctionnalités du Backend

### 1. Agents LangGraph

Le backend inclut plusieurs agents intelligents:

- **PandasAgent**: Analyse de données avec Pandas
- **MatplotlibAgent**: Génération de graphiques
- **InterpreterAgent**: Interprétation des résultats
- **SmartPandasAgent**: Analyse intelligente avec génération de code

### 2. API Endpoints

#### Analyse de données
```
POST /langgraph/analyze
```

#### Exécution de commandes bash
```
POST /bash/execute
{
  "command": "ls -la",
  "working_dir": "/path/to/dir",
  "timeout": 30
}
```

#### Pandas API
```
POST /pandas/analyze
POST /pandas/query
```

#### États Financiers SYSCOHADA
```
POST /etats-financiers/generate
```

#### Échantillonnage Audit
```
POST /echantillonnage/calculate
```

### 3. Documentation API Interactive

Une fois le serveur démarré, accédez à la documentation Swagger:

```
http://localhost:5000/docs
```

Ou la documentation ReDoc:

```
http://localhost:5000/redoc
```

## Intégration avec E-audit (Frontend Electron)

### Configuration du frontend

Dans votre application Electron, configurez l'URL du backend:

```javascript
// renderer/config.js
const BACKEND_URL = 'http://localhost:5000';

// Pour accès réseau
// const BACKEND_URL = 'http://192.168.1.100:5000';
```

### Exemple d'appel API depuis le frontend

```javascript
// Analyse de données
async function analyzeData(file) {
  const formData = new FormData();
  formData.append('file', file);
  formData.append('question', 'Analyse complète des données');
  
  const response = await fetch(`${BACKEND_URL}/langgraph/analyze`, {
    method: 'POST',
    body: formData
  });
  
  const result = await response.json();
  return result;
}

// Exécution de commande bash
async function executeBashCommand(command) {
  const response = await fetch(`${BACKEND_URL}/bash/execute`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      command: command,
      timeout: 30
    })
  });
  
  const result = await response.json();
  return result;
}
```

## Sécurité

### Commandes bash interdites

Le module bash_executor bloque automatiquement les commandes dangereuses:
- `rm -rf /`
- `format`
- `del /f /s /q`
- `shutdown`
- `reboot`
- `mkfs`
- `dd if=`

### CORS

Le backend est configuré avec CORS ouvert (`allow_origins=["*"]`).

**Pour la production**, modifiez dans `main.py`:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://votre-domaine.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
```

## Dépannage

### Erreur: "conda: command not found"

Assurez-vous que Miniconda/Anaconda est installé et dans le PATH.

**Windows**: Utilisez "Anaconda Prompt" au lieu de CMD standard.

### Erreur: Port 5000 déjà utilisé

Changez le port:

```bash
python main.py --host 0.0.0.0 --port 5001
```

### Erreur: Module 'langgraph' not found

Réinstallez les dépendances:

```bash
conda activate eaudit-backend
pip install -r requirements.txt --force-reinstall
```

### Erreur: API Key invalide

Vérifiez vos clés API dans le fichier `.env` ou directement dans les fichiers de configuration.

## Mise à jour

Pour mettre à jour les dépendances:

```bash
conda activate eaudit-backend
pip install -r requirements.txt --upgrade
```

## Désinstallation

Pour supprimer l'environnement:

```bash
conda deactivate
conda env remove -n eaudit-backend
```

## Support

Pour toute question ou problème:
1. Vérifiez les logs du serveur
2. Consultez la documentation API: http://localhost:5000/docs
3. Vérifiez que toutes les dépendances sont installées

## Architecture

```
py_backend/
├── main.py                    # Point d'entrée principal
├── requirements.txt           # Dépendances Python
├── langgraph_workflow.py      # Workflow multi-agents
├── bash_executor.py           # Exécuteur de commandes bash
├── pandas_agent.py            # Agent Pandas avec LLM
├── pandas_api.py              # API Pandas sans LLM
├── etats_financiers.py        # États financiers SYSCOHADA
├── echantillonnage.py         # Échantillonnage audit
├── mcp_server.py              # MCP Tools pour agents
├── setup-conda-env.bat        # Script d'installation
└── start-backend.bat          # Script de démarrage
```

## Prochaines étapes

1. ✅ Installer l'environnement conda
2. ✅ Démarrer le backend
3. 🔄 Configurer les clés API dans `.env`
4. 🔄 Tester les endpoints via Swagger UI
5. 🔄 Intégrer avec le frontend E-audit
