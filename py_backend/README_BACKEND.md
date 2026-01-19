# Backend Python E-audit - Installation Réussie ✅

## Statut de l'installation

✅ **Environnement conda créé**: `eaudit-backend` (Python 3.11.14)  
✅ **Dépendances installées**: 16/16 modules principaux  
✅ **Modules locaux**: 8/8 modules fonctionnels  
✅ **Bash Executor**: Intégré et prêt  

## Démarrage Rapide

### Option 1: Script automatique (Recommandé)

```bash
cd py_backend
start-backend.bat
```

### Option 2: Manuel

```bash
# Activer l'environnement
conda activate eaudit-backend

# Démarrer le serveur
cd py_backend
python main.py --host 0.0.0.0 --port 5000
```

Le backend sera accessible sur:
- **Local**: http://localhost:5000
- **Réseau**: http://[VOTRE_IP]:5000
- **Documentation API**: http://localhost:5000/docs

## Modules Installés

### Dépendances Principales
- ✅ FastAPI 0.115.0 - Framework web
- ✅ Uvicorn 0.32.0 - Serveur ASGI
- ✅ Pydantic 2.9.0 - Validation de données
- ✅ Pandas 2.3.3 - Analyse de données
- ✅ NumPy 2.4.1 - Calculs numériques
- ✅ Matplotlib 3.10.8 - Graphiques
- ✅ LangChain 1.2.6 - Framework LLM
- ✅ LangGraph 1.0.6 - Workflow multi-agents
- ✅ Google Generative AI 0.8.6 - Gemini API
- ✅ OpenPyXL 3.1.5 - Fichiers Excel
- ✅ PyPDF2 3.0.1 - Fichiers PDF
- ✅ python-docx 1.2.0 - Fichiers Word
- ✅ BeautifulSoup4 4.14.3 - Parsing HTML

### Modules Backend
- ✅ `main.py` - Point d'entrée principal
- ✅ `langgraph_workflow.py` - Workflow multi-agents
- ✅ `bash_executor.py` - **NOUVEAU** Exécuteur de commandes
- ✅ `pandas_api.py` - API Pandas
- ✅ `pandas_agent.py` - Agent Pandas avec LLM
- ✅ `etats_financiers.py` - États financiers SYSCOHADA
- ✅ `echantillonnage.py` - Échantillonnage audit
- ✅ `mcp_server.py` - MCP Tools

## Fonctionnalités Disponibles

### 1. Agents LangGraph Multi-Agents

**Endpoint**: `POST /langgraph/analyze`

Workflow intelligent avec 3 agents:
- **PandasAgent**: Analyse de données avec insights détaillés
- **MatplotlibAgent**: Génération de graphiques (histogrammes, boxplots, corrélations)
- **InterpreterAgent**: Interprétation des résultats avec recommandations

**Exemple d'utilisation**:
```javascript
const formData = new FormData();
formData.append('file', excelFile);
formData.append('question', 'Analyse complète des données financières');

const response = await fetch('http://localhost:5000/langgraph/analyze', {
  method: 'POST',
  body: formData
});

const result = await response.json();
// result contient: analysis, charts, interpretations, tables_html
```

### 2. Exécuteur de Commandes Bash ⚡ NOUVEAU

**Endpoint**: `POST /bash/execute`

Permet aux agents d'exécuter des commandes système de manière sécurisée.

**Exemple d'utilisation**:
```javascript
const response = await fetch('http://localhost:5000/bash/execute', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    command: 'dir',  // Windows
    // command: 'ls -la',  // Unix/Linux
    working_dir: 'C:\\Users\\Documents',
    timeout: 30
  })
});

const result = await response.json();
console.log(result.stdout);
```

**Sécurité**: Les commandes dangereuses sont automatiquement bloquées:
- `rm -rf /`, `format`, `shutdown`, `reboot`, etc.

### 3. API Pandas

**Endpoints**:
- `POST /pandas/analyze` - Analyse de fichiers Excel/CSV
- `POST /pandas/query` - Requêtes sur les données

### 4. États Financiers SYSCOHADA

**Endpoint**: `POST /etats-financiers/generate`

Génération automatique des états financiers selon les normes SYSCOHADA.

### 5. Échantillonnage Audit

**Endpoint**: `POST /echantillonnage/calculate`

Calcul de la taille d'échantillon pour les audits.

## Configuration

### Variables d'environnement

Créez un fichier `.env` dans `py_backend/`:

```env
# Google AI Studio (Gemini) - Clés API avec rotation
GOOGLE_API_KEY_1=AIzaSyCR-LFkvj--6UtTz7_-HSnN2n9WE6b23k8
GOOGLE_API_KEY_2=AIzaSyB9Pu_TIfo9XrkRrwSrqco-1fCZeBSqQc0
GOOGLE_API_KEY_3=AIzaSyAC97qhhLcVytQ6H9KnnP3ILEmjCwjomuM

# OpenAI (optionnel)
OPENAI_API_KEY=votre_cle_api_openai

# Neo4j (optionnel - pour LightRAG)
NEO4J_URI=neo4j://localhost:7687
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=password
```

**Note**: Le backend utilise déjà 5 clés Google AI Studio configurées dans `langgraph_workflow.py` avec rotation automatique.

### Accès réseau externe

Le serveur est configuré pour accepter les connexions depuis le réseau local (`--host 0.0.0.0`).

**Trouver votre IP locale**:

Windows:
```bash
ipconfig
```

Linux/Mac:
```bash
ifconfig
# ou
ip addr show
```

Les clients externes peuvent accéder via:
```
http://[VOTRE_IP]:5000
```

## Intégration avec E-audit (Frontend Electron)

### Configuration du frontend

Créez ou modifiez `renderer/config.js`:

```javascript
// Configuration du backend
const BACKEND_CONFIG = {
  // Pour développement local
  local: 'http://localhost:5000',
  
  // Pour accès réseau (remplacez par votre IP)
  network: 'http://192.168.1.100:5000',
  
  // URL active
  get url() {
    return this.local; // ou this.network pour accès réseau
  }
};

export default BACKEND_CONFIG;
```

### Exemple d'intégration complète

```javascript
import BACKEND_CONFIG from './config.js';

// Analyse de données avec LangGraph
async function analyzeDataWithAgents(file, question) {
  const formData = new FormData();
  formData.append('file', file);
  formData.append('question', question);
  
  try {
    const response = await fetch(`${BACKEND_CONFIG.url}/langgraph/analyze`, {
      method: 'POST',
      body: formData
    });
    
    if (!response.ok) {
      throw new Error(`HTTP ${response.status}`);
    }
    
    const result = await response.json();
    
    // Afficher les résultats
    displayAnalysis(result.analysis);
    displayCharts(result.charts);
    displayInterpretations(result.interpretations);
    displayTables(result.tables_html);
    
    return result;
  } catch (error) {
    console.error('Erreur analyse:', error);
    throw error;
  }
}

// Exécuter une commande bash
async function executeBashCommand(command, workingDir = null) {
  try {
    const response = await fetch(`${BACKEND_CONFIG.url}/bash/execute`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        command: command,
        working_dir: workingDir,
        timeout: 30
      })
    });
    
    const result = await response.json();
    
    if (result.success) {
      console.log('Sortie:', result.stdout);
      return result.stdout;
    } else {
      console.error('Erreur:', result.stderr);
      throw new Error(result.stderr);
    }
  } catch (error) {
    console.error('Erreur commande bash:', error);
    throw error;
  }
}

// Utilisation
document.getElementById('analyzeBtn').addEventListener('click', async () => {
  const fileInput = document.getElementById('fileInput');
  const file = fileInput.files[0];
  
  if (file) {
    const result = await analyzeDataWithAgents(
      file,
      'Analyse complète avec détection des anomalies'
    );
    console.log('Analyse terminée:', result);
  }
});
```

## Documentation API Interactive

Une fois le serveur démarré, accédez à:

**Swagger UI**: http://localhost:5000/docs  
**ReDoc**: http://localhost:5000/redoc

Vous pouvez tester tous les endpoints directement depuis l'interface.

## Tests

### Test de l'installation

```bash
conda activate eaudit-backend
cd py_backend
python test-installation.py
```

### Test du serveur

```bash
# Terminal 1: Démarrer le serveur
conda activate eaudit-backend
python main.py --host 0.0.0.0 --port 5000

# Terminal 2: Tester avec curl
curl http://localhost:5000/bash/test
```

## Dépannage

### Erreur: "conda: command not found"

Utilisez "Anaconda Prompt" au lieu de CMD standard.

### Erreur: Port 5000 déjà utilisé

Changez le port:
```bash
python main.py --host 0.0.0.0 --port 5001
```

### Erreur: Module non trouvé

Réinstallez les dépendances:
```bash
conda activate eaudit-backend
pip install -r requirements.txt --force-reinstall
```

### Erreur CORS depuis le frontend

Le backend est configuré avec CORS ouvert. Si vous avez des problèmes, vérifiez que:
1. Le serveur est bien démarré
2. L'URL est correcte (http://localhost:5000)
3. Le firewall n'est pas bloqué

## Architecture du Système

```
E-audit/
├── renderer/                    # Frontend Electron
│   ├── renderer.js
│   ├── config.js               # Configuration backend
│   └── ...
├── server/                      # Serveur Node.js
│   └── providers/
└── py_backend/                  # Backend Python ⭐
    ├── main.py                  # Point d'entrée
    ├── langgraph_workflow.py    # Agents multi-agents
    ├── bash_executor.py         # Exécuteur bash ⚡ NOUVEAU
    ├── pandas_agent.py          # Agent Pandas + LLM
    ├── pandas_api.py            # API Pandas
    ├── etats_financiers.py      # États financiers
    ├── echantillonnage.py       # Échantillonnage
    ├── mcp_server.py            # MCP Tools
    ├── requirements.txt         # Dépendances
    ├── setup-conda-env.bat      # Installation
    ├── start-backend.bat        # Démarrage
    └── test-installation.py     # Tests
```

## Prochaines Étapes

1. ✅ Installation terminée
2. ✅ Backend fonctionnel
3. 🔄 Configurer les clés API dans `.env` (optionnel)
4. 🔄 Tester les endpoints via Swagger UI
5. 🔄 Intégrer avec le frontend E-audit
6. 🔄 Déployer pour accès réseau

## Support

Pour toute question:
1. Vérifiez les logs du serveur
2. Consultez la documentation API: http://localhost:5000/docs
3. Testez avec `test-installation.py`

## Changelog

### Version 1.0.0 (Actuelle)
- ✅ Installation environnement conda
- ✅ 16 dépendances principales installées
- ✅ 8 modules backend fonctionnels
- ✅ **NOUVEAU**: Bash Executor intégré
- ✅ Accès réseau configuré
- ✅ Documentation complète
- ✅ Scripts d'installation et démarrage
