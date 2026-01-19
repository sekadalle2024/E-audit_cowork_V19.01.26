# 🎉 E-audit - Agents + Serveurs MCP

## Vue d'Ensemble Complète

E-audit est maintenant une **plateforme d'automatisation complète** avec :

### 🤖 2 Agents Puissants

#### 🐍 Agent Cowork (Python)
- Python REPL sécurisé
- Data analysis (Pandas, NumPy)
- Web automation (Playwright, Selenium)
- HTTP requests (requests, httpx)
- Bash executor

#### 🎨 Agent JS Viz (JavaScript)
- JavaScript REPL sécurisé
- D3.js visualizations
- Shadcn/UI components
- LangGraph workflow
- **17 outils MCP** ← NOUVEAU !

### 🔧 3 Serveurs MCP

#### 1. Shadcn MCP Server (6 outils)
- `shadcn_button` - Boutons
- `shadcn_card` - Cartes
- `shadcn_form` - Formulaires
- `shadcn_table` - Tables
- `shadcn_dialog` - Dialogs
- `shadcn_alert` - Alertes

#### 2. D3.js MCP Server (5 outils)
- `d3_bar_chart` - Graphique en barres
- `d3_line_chart` - Graphique en ligne
- `d3_pie_chart` - Graphique circulaire
- `d3_scatter_plot` - Nuage de points
- `d3_area_chart` - Graphique en aires

#### 3. Context7 MCP Server (3 outils)
- `context7_search_docs` - Recherche documentation
- `context7_get_component_example` - Exemples de composants
- `context7_get_api_reference` - Référence API

**Base de connaissances** : React, D3.js, Shadcn/UI

---

## 🚀 Installation Rapide

### 1. Installation Complète

```bash
# Installer toutes les dépendances
npm install

# Installer les serveurs MCP
install-mcp-servers.bat

# Installer les outils web Python (optionnel)
cd py_backend
install-web-tools.bat
cd ..
```

### 2. Démarrage

```bash
# Démarrer tous les services
start-all.bat

# Cela démarre :
# - Backend Python (port 5000)
# - Serveur Node.js (port 3001)
# - Application Electron
# - 3 Serveurs MCP
```

### 3. Test

```bash
# Tester les serveurs MCP
node test-mcp-servers.js

# Tester l'agent JS Viz
node test-jsviz-agent.js

# Tester l'agent Cowork
python test-agent-cowork.py
```

---

## 📝 Utilisation

### Dans l'Application

1. **Sélectionnez un agent** :
   - **Agent Cowork** pour Python, data science, web automation
   - **Agent JS Viz** pour JavaScript, D3.js, Shadcn/UI

2. **Posez votre question**

3. **L'agent utilise automatiquement les outils MCP**

### Exemples de Requêtes

#### Agent Cowork 🐍

```
"Analyse ce fichier CSV et crée un graphique"
"Va sur google.com et cherche Python tutorials"
"Fais une requête GET sur cette API"
"Calcule la moyenne de ces données avec Pandas"
```

#### Agent JS Viz 🎨

```
"Crée un bouton destructive avec le texte Delete"
→ Utilise shadcn_button

"Crée un graphique en barres avec les ventes"
→ Utilise d3_bar_chart

"Comment utiliser useState en React?"
→ Utilise context7_search_docs

"Crée un formulaire de contact complet"
→ Utilise shadcn_form

"Crée un dashboard avec plusieurs graphiques"
→ Utilise d3_bar_chart + d3_line_chart + shadcn_card
```

---

## 📊 Architecture Complète

```
E-audit Application
    │
    ├─ Agent Cowork (Python)
    │   ├─ Python REPL
    │   ├─ Pandas, NumPy
    │   ├─ Playwright, Selenium
    │   ├─ requests, httpx
    │   └─ Bash Executor
    │
    └─ Agent JS Viz (JavaScript)
        ├─ JavaScript REPL
        ├─ LangGraph Workflow
        │   ├─ Analyze
        │   ├─ Execute JS
        │   ├─ Generate D3
        │   ├─ Generate Shadcn
        │   └─ Format Response
        │
        └─ MCP Servers (17 outils)
            ├─ Shadcn (6)
            ├─ D3.js (5)
            └─ Context7 (3)
```

---

## 📚 Documentation

### Guides Principaux
- **README_MCP.md** - Ce fichier (vue d'ensemble)
- **AGENTS_OVERVIEW.md** - Comparaison des agents
- **MCP_SERVERS_GUIDE.md** - Guide complet des 17 outils MCP
- **MCP_INTEGRATION_SUMMARY.md** - Résumé de l'intégration

### Agents
- **AGENT_COWORK_GUIDE.md** - Guide Agent Cowork
- **JSVIZ_AGENT_GUIDE.md** - Guide Agent JS Viz
- **JSVIZ_AGENT_SUMMARY.md** - Résumé Agent JS Viz

### Outils Spécifiques
- **py_backend/WEB_TOOLS_GUIDE.md** - Outils web (Playwright, Selenium)
- **RESUME_WEB_INTEGRATION.md** - Intégration web
- **WEB_BROWSER_INTEGRATION.md** - Détails web browser

### Installation & Build
- **INSTALLATION_CLIENT.md** - Installation client
- **BUILD_GUIDE.md** - Guide de build
- **PROVIDERS_GUIDE.md** - Guide des providers

---

## 🎯 Cas d'Usage

### 1. Data Science & Visualisation

**Agent Cowork** :
```
"Analyse ce CSV avec Pandas et calcule les statistiques"
```

**Agent JS Viz** :
```
"Crée un dashboard avec graphiques D3.js"
```

### 2. Web Automation

**Agent Cowork** :
```
"Va sur ce site et récupère les données"
"Remplis ce formulaire automatiquement"
"Prends une capture d'écran de la page"
```

### 3. Prototypage UI

**Agent JS Viz** :
```
"Crée un formulaire de connexion avec validation"
"Génère une table de données avec tri"
"Crée un dashboard admin complet"
```

### 4. Documentation & Apprentissage

**Agent JS Viz** :
```
"Comment utiliser useEffect en React?"
"Montre-moi un exemple de scaleLinear en D3.js"
"Quels sont les variants du composant Button Shadcn?"
```

### 5. Workflows Combinés

```
1. Agent Cowork : "Récupère les données de l'API"
2. Agent Cowork : "Analyse avec Pandas"
3. Agent JS Viz : "Crée un dashboard avec les résultats"
```

---

## 🔧 Configuration

### Serveurs MCP

Fichier : `.kiro/settings/mcp.json`

```json
{
  "mcpServers": {
    "shadcn": {
      "command": "node",
      "args": ["server/mcp/shadcn-mcp-server.js"],
      "disabled": false,
      "autoApprove": ["shadcn_button", "shadcn_card"]
    },
    "d3": {
      "command": "node",
      "args": ["server/mcp/d3-mcp-server.js"],
      "disabled": false,
      "autoApprove": ["d3_bar_chart", "d3_line_chart"]
    },
    "context7": {
      "command": "node",
      "args": ["server/mcp/context7-mcp-server.js"],
      "disabled": false,
      "autoApprove": ["context7_search_docs"]
    }
  }
}
```

### Variables d'Environnement

Fichier : `.env`

```env
# Agent Cowork
COWORK_BACKEND_URL=http://localhost:5000

# Agent JS Viz
SYNTHETIC_API_KEY=syn_02f6c98cf1e6267ffadb3da50ee16534

# Ports
PYTHON_BACKEND_PORT=5000
NODE_SERVER_PORT=3001
```

---

## 📈 Statistiques

### Capacités Totales

| Catégorie | Nombre |
|-----------|--------|
| **Agents** | 2 |
| **Serveurs MCP** | 3 |
| **Outils MCP** | 17 |
| **Librairies Python** | 15+ |
| **Providers LLM** | 6 |

### Outils par Catégorie

**Shadcn/UI** : 6 outils
- Boutons, Cartes, Formulaires, Tables, Dialogs, Alertes

**D3.js** : 5 outils
- Bar, Line, Pie, Scatter, Area charts

**Context7** : 3 outils
- Recherche, Exemples, Référence API

**Python** : 15+ librairies
- Pandas, NumPy, Matplotlib, Playwright, Selenium, etc.

**JavaScript** : REPL complet
- Tous les objets JavaScript natifs

---

## 🔐 Sécurité

### Isolation
- Agents s'exécutent dans des processus séparés
- Serveurs MCP isolés (stdio)
- REPLs sécurisés (sandbox)

### Validation
- Paramètres validés (JSON Schema)
- Timeout automatique
- Gestion des erreurs

### Restrictions
- Pas d'accès système non autorisé
- Pas d'exécution de code malveillant
- Logs de toutes les opérations

---

## 🐛 Dépannage

### Problème : Agent ne répond pas

```bash
# Vérifier les services
# Backend Python
cd py_backend
start-backend.bat

# Serveur Node.js
node server/server.js
```

### Problème : Serveur MCP ne démarre pas

```bash
# Réinstaller les dépendances
cd server/mcp
npm install

# Tester manuellement
node shadcn-mcp-server.js
```

### Problème : Erreur de dépendances

```bash
# Réinstaller tout
npm install
cd server/mcp
npm install
cd ../../py_backend
pip install -r requirements.txt
```

---

## 📖 Ressources

### Documentation Officielle
- [MCP Protocol](https://modelcontextprotocol.io/)
- [LangGraph](https://langchain-ai.github.io/langgraphjs/)
- [Shadcn/UI](https://ui.shadcn.com/)
- [D3.js](https://d3js.org/)
- [React](https://react.dev/)
- [Playwright](https://playwright.dev/)

### Code Source
- GitHub : (votre repo)
- Serveurs MCP : `server/mcp/`
- Agents : `server/agents/` et `py_backend/`

---

## 🎉 Résultat Final

### E-audit est maintenant :

✅ **2 Agents Puissants**
- Agent Cowork (Python)
- Agent JS Viz (JavaScript)

✅ **17 Outils MCP**
- 6 Shadcn/UI
- 5 D3.js
- 3 Context7
- 3 Documentation

✅ **Écosystème Complet**
- Data science
- Web automation
- Visualisations
- UI components
- Documentation

✅ **Production Ready**
- Tests automatisés
- Documentation complète
- Scripts d'installation
- Configuration flexible

---

## 🚀 Démarrage Rapide

```bash
# 1. Installation
install-mcp-servers.bat

# 2. Démarrage
start-all.bat

# 3. Test
node test-mcp-servers.js

# 4. Utilisation
# Ouvrez l'application
# Sélectionnez "Agent JS Viz"
# Testez : "Crée un bouton Shadcn"
```

---

**E-audit : La plateforme d'automatisation et de développement la plus complète !** 🎉🚀

- 🐍 Python + 🎨 JavaScript
- 🤖 2 Agents + 🔧 17 Outils MCP
- 📊 Data Science + 🎨 Visualisations
- 🌐 Web Automation + 🎯 UI Components

**Tout ce dont vous avez besoin pour automatiser, analyser, visualiser et développer !**
