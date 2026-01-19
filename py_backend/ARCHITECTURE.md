# Architecture Backend Python E-audit

## Vue d'ensemble

```
┌─────────────────────────────────────────────────────────────┐
│                    Frontend Electron                         │
│                  (renderer/renderer.js)                      │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │         Backend Config (backend-config.js)            │  │
│  │  - API Client                                         │  │
│  │  - Endpoints Configuration                            │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                            │
                            │ HTTP/REST
                            ▼
┌─────────────────────────────────────────────────────────────┐
│              Backend Python (FastAPI)                        │
│                   main.py (Port 5000)                        │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              Routers (Endpoints)                      │  │
│  │                                                        │  │
│  │  • /langgraph/*    - Workflow Multi-Agents           │  │
│  │  • /bash/*         - Bash Executor                   │  │
│  │  • /pandas/*       - Pandas API                      │  │
│  │  • /etats-financiers/* - États Financiers           │  │
│  │  • /echantillonnage/*  - Échantillonnage            │  │
│  │  • /mcp/*          - MCP Tools                       │  │
│  └──────────────────────────────────────────────────────┘  │
│                            │                                 │
│                            ▼                                 │
│  ┌──────────────────────────────────────────────────────┐  │
│  │           LangGraph Workflow                          │  │
│  │                                                        │  │
│  │  ┌──────────────┐  ┌──────────────┐  ┌────────────┐ │  │
│  │  │ PandasAgent  │→ │MatplotlibAgent│→│Interpreter │ │  │
│  │  │              │  │               │  │   Agent    │ │  │
│  │  │ - Analyse    │  │ - Graphiques  │  │ - Insights │ │  │
│  │  │ - Stats      │  │ - Corrélations│  │ - Recomm.  │ │  │
│  │  └──────────────┘  └──────────────┘  └────────────┘ │  │
│  └──────────────────────────────────────────────────────┘  │
│                            │                                 │
│                            ▼                                 │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              LLM Provider (Gemini)                    │  │
│  │  - 5 API Keys avec rotation                          │  │
│  │  - gemini-1.5-flash                                  │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

## Modules Principaux

### 1. main.py
Point d'entrée principal du backend.

**Responsabilités**:
- Configuration FastAPI
- Chargement des routers
- Middleware CORS
- Gestion des erreurs globales

### 2. langgraph_workflow.py
Workflow multi-agents avec LangGraph.

**Agents**:
- **PandasAgent**: Analyse de données
- **MatplotlibAgent**: Génération de graphiques
- **InterpreterAgent**: Interprétation des résultats

**Flux**:
```
Upload File → PandasAgent → MatplotlibAgent → InterpreterAgent → Results
```

### 3. bash_executor.py (NOUVEAU)
Exécuteur de commandes système sécurisé.

**Fonctionnalités**:
- Exécution de commandes bash/shell
- Timeout configurable
- Blocage des commandes dangereuses
- Support Windows/Linux/Mac

**Sécurité**:
- Liste noire de commandes interdites
- Validation des entrées
- Isolation des processus

### 4. pandas_agent.py
Agent Pandas avec LLM pour analyse avancée.

**Fonctionnalités**:
- Analyse exploratoire automatique
- Génération de code Python dynamique
- Intégration avec Gemini

### 5. pandas_api.py
API Pandas sans LLM pour analyses rapides.

**Fonctionnalités**:
- Statistiques descriptives
- Filtrage et agrégation
- Export de résultats

### 6. etats_financiers.py
Génération d'états financiers SYSCOHADA.

**États générés**:
- Bilan
- Compte de résultat
- Tableau de flux de trésorerie
- Notes annexes

### 7. echantillonnage.py
Calcul de taille d'échantillon pour audits.

**Méthodes**:
- Échantillonnage statistique
- Échantillonnage monétaire
- Calcul de risques

### 8. mcp_server.py
MCP Tools pour les agents LangGraph.

**Outils disponibles**:
- Recherche de fichiers
- Lecture de fichiers
- Calculs mathématiques
- Conversions

## Flux de Données

### Analyse LangGraph

```
1. Frontend envoie fichier Excel
   ↓
2. main.py reçoit la requête
   ↓
3. langgraph_workflow.py traite
   ↓
4. PandasAgent analyse les données
   - Statistiques descriptives
   - Détection d'anomalies
   - Corrélations
   ↓
5. MatplotlibAgent génère graphiques
   - Histogrammes
   - Box plots
   - Matrices de corrélation
   ↓
6. InterpreterAgent interprète
   - Résumé exécutif
   - Risques identifiés
   - Recommandations
   ↓
7. Résultats retournés au frontend
   - JSON avec analysis, charts, interpretations
```

### Exécution Bash

```
1. Frontend envoie commande
   ↓
2. bash_executor.py valide
   - Vérification liste noire
   - Validation syntaxe
   ↓
3. Exécution sécurisée
   - subprocess.run()
   - Timeout appliqué
   ↓
4. Résultats capturés
   - stdout
   - stderr
   - return_code
   ↓
5. Retour au frontend
```

## Configuration

### Variables d'environnement

```env
# Google AI Studio (Gemini)
GOOGLE_API_KEY=votre_cle

# OpenAI (optionnel)
OPENAI_API_KEY=votre_cle

# Neo4j (optionnel)
NEO4J_URI=neo4j://localhost:7687
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=password
```

### Rotation des clés API

Le système utilise 5 clés Google AI Studio avec rotation automatique:

```python
GEMINI_API_KEYS = [
    "AIzaSyCR-LFkvj--6UtTz7_-HSnN2n9WE6b23k8",
    "AIzaSyB9Pu_TIfo9XrkRrwSrqco-1fCZeBSqQc0",
    "AIzaSyAC97qhhLcVytQ6H9KnnP3ILEmjCwjomuM",
    "AIzaSyAOuno4__FJ-2uh-q1rvjZ5PrSJZqCfhMw",
    "AIzaSyA5k_hX5-gwC1drguyJY_S-c00RbDVIf9w",
]
```

## Sécurité

### CORS
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # À restreindre en production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
```

### Bash Executor
```python
forbidden_commands = [
    'rm -rf /',
    'format',
    'del /f /s /q',
    'shutdown',
    'reboot',
    'mkfs',
    'dd if='
]
```

## Performance

### Optimisations
- Cache des instances LLM
- Traitement asynchrone avec asyncio
- Batch processing pour embeddings
- Compression des réponses

### Limites
- Timeout par défaut: 60 secondes
- Taille max fichier: 100 MB
- Concurrent requests: Illimité (FastAPI)

## Extensibilité

### Ajouter un nouvel agent

1. Créer le fichier `mon_agent.py`:
```python
from fastapi import APIRouter

router = APIRouter(prefix="/mon-agent", tags=["Mon Agent"])

@router.post("/action")
async def action():
    return {"result": "success"}
```

2. Importer dans `main.py`:
```python
from mon_agent import router as mon_agent_router
app.include_router(mon_agent_router)
```

### Ajouter un nouvel outil MCP

Modifier `mcp_server.py`:
```python
@mcp_server.tool()
def mon_outil(param: str) -> str:
    """Description de l'outil"""
    return f"Résultat: {param}"
```

## Monitoring

### Logs
```python
logger.info("Message d'information")
logger.warning("Avertissement")
logger.error("Erreur")
```

### Métriques
- Temps de réponse par endpoint
- Nombre de requêtes
- Erreurs par type

## Déploiement

### Développement
```bash
python main.py --host 127.0.0.1 --port 5000
```

### Production
```bash
python main.py --host 0.0.0.0 --port 5000
```

### Docker (optionnel)
```dockerfile
FROM python:3.11
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "main.py", "--host", "0.0.0.0", "--port", "5000"]
```

## Tests

### Test unitaire
```bash
pytest test_*.py
```

### Test d'intégration
```bash
python test-installation.py
```

### Test de charge
```bash
locust -f locustfile.py
```
