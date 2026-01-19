# E-audit - Plateforme d'Automatisation Complète

> Assistant IA multi-agents avec Python, JavaScript, MCP et n8n Agent Builder

## 🎯 Vue d'Ensemble

E-audit est une **plateforme d'automatisation complète** qui combine :

- 🐍 **Agent Cowork** - Python, data science, web automation
- 🎨 **Agent JS Viz** - JavaScript, D3.js, Shadcn/UI
- 🔧 **17 Outils MCP** - Shadcn, D3.js, Context7
- 🔄 **n8n Agent Builder** - Workflows visuels, 400+ intégrations

## ✨ Fonctionnalités

### Agents Intelligents

- **Agent Cowork** : Python REPL, Pandas, NumPy, Playwright, Selenium
- **Agent JS Viz** : JavaScript REPL, D3.js, Shadcn/UI, LangGraph

### Serveurs MCP (17 outils)

- **Shadcn** (6) : button, card, form, table, dialog, alert
- **D3.js** (5) : bar, line, pie, scatter, area charts
- **Context7** (3) : search docs, examples, API reference

### Agent Builder n8n

- Interface drag-and-drop
- 400+ nodes d'intégration
- Scheduling et webhooks
- Workflows réutilisables

## 🚀 Installation Rapide

```bash
# 1. Cloner le repo
git clone https://github.com/votre-repo/e-audit.git
cd e-audit

# 2. Installer les dépendances
npm install

# 3. Installer les serveurs MCP
install-mcp-servers.bat

# 4. Installer n8n (optionnel)
npm install n8n

# 5. Setup Python backend
cd py_backend
setup-conda-env.bat
cd ..

# 6. Démarrer tout
start-all-with-n8n.bat
```

## 📝 Utilisation

### Chat avec les Agents

1. Sélectionnez un agent (Cowork ou JS Viz)
2. Posez votre question
3. L'agent traite et répond

**Exemples** :
```
Agent Cowork: "Analyse ce CSV avec Pandas"
Agent JS Viz: "Crée un graphique en barres"
```

### Agent Builder (n8n)

1. Cliquez sur "Agent Builder"
2. Créez des workflows visuels
3. Combinez agents et intégrations
4. Automatisez vos tâches

## 📚 Documentation

### Guides Principaux
- **README.md** - Ce fichier
- **AGENTS_OVERVIEW.md** - Comparaison des agents
- **README_MCP.md** - Vue d'ensemble MCP

### Agents
- **AGENT_COWORK_GUIDE.md** - Guide Agent Cowork
- **JSVIZ_AGENT_GUIDE.md** - Guide Agent JS Viz

### MCP
- **MCP_SERVERS_GUIDE.md** - Guide des 17 outils MCP
- **MCP_INTEGRATION_SUMMARY.md** - Résumé MCP

### n8n
- **N8N_INSTALLATION_GUIDE.md** - Guide n8n
- **N8N_INTEGRATION_SUMMARY.md** - Résumé n8n

### Installation
- **INSTALLATION_CLIENT.md** - Installation client
- **BUILD_GUIDE.md** - Guide de build

## 🏗️ Architecture

```
E-audit Desktop Application
    │
    ├─ Agent Cowork (Python - Port 5000)
    │   ├─ Python REPL
    │   ├─ Pandas, NumPy, Matplotlib
    │   ├─ Playwright, Selenium
    │   └─ requests, httpx
    │
    ├─ Agent JS Viz (JavaScript - Port 3001)
    │   ├─ JavaScript REPL
    │   ├─ LangGraph Workflow
    │   └─ MCP Servers (17 outils)
    │       ├─ Shadcn (6)
    │       ├─ D3.js (5)
    │       └─ Context7 (3)
    │
    └─ n8n Agent Builder (Port 5678)
        ├─ Interface visuelle
        ├─ 2 Nodes E-audit
        └─ 400+ Nodes standards
```

## 🎯 Cas d'Usage

### 1. Data Science
```
Agent Cowork → Analyse CSV → Statistiques
Agent JS Viz → Visualisations D3.js
```

### 2. Web Automation
```
Agent Cowork → Playwright → Scraping
Agent Cowork → Analyse → Données
Agent JS Viz → Dashboard
```

### 3. Prototypage UI
```
Agent JS Viz → Composants Shadcn
Agent JS Viz → Graphiques D3.js
```

### 4. Workflows Automatisés
```
n8n → Schedule → Agent Cowork → Agent JS Viz → Email
```

## 🔧 Configuration

### Ports

- Backend Python : **5000**
- Serveur Node.js : **3001**
- n8n : **5678**

### Variables d'Environnement

Créez `.env` :

```env
# Agents
COWORK_BACKEND_URL=http://localhost:5000
SYNTHETIC_API_KEY=syn_02f6c98cf1e6267ffadb3da50ee16534

# n8n
N8N_PORT=5678
N8N_HOST=localhost
```

## 📊 Statistiques

| Catégorie | Nombre |
|-----------|--------|
| **Agents** | 2 |
| **Serveurs MCP** | 3 |
| **Outils MCP** | 17 |
| **Nodes n8n** | 2 + 400+ |
| **Librairies Python** | 15+ |
| **Providers LLM** | 6 |

## 🛠️ Technologies

### Frontend
- Electron
- HTML/CSS/JavaScript
- Webview pour n8n

### Backend
- Node.js + Express
- Python + Flask
- LangGraph (Python & JS)

### Agents
- LangChain
- LangGraph
- MCP Protocol

### Automation
- n8n
- Playwright
- Selenium

## 🔐 Sécurité

- REPLs sécurisés (sandbox)
- Serveurs MCP isolés
- Pas d'accès système non autorisé
- Validation des paramètres
- Timeout automatique

## 🐛 Dépannage

### Agent ne répond pas

```bash
# Backend Python
cd py_backend
start-backend.bat

# Serveur Node.js
node server/server.js
```

### MCP ne fonctionne pas

```bash
# Réinstaller
install-mcp-servers.bat

# Tester
node test-mcp-servers.js
```

### n8n ne démarre pas

```bash
# Installer
npm install n8n

# Démarrer
node server/n8n-server.js
```

## 📖 Ressources

### Documentation Officielle
- [LangGraph](https://langchain-ai.github.io/langgraphjs/)
- [MCP Protocol](https://modelcontextprotocol.io/)
- [n8n](https://docs.n8n.io/)
- [Shadcn/UI](https://ui.shadcn.com/)
- [D3.js](https://d3js.org/)

### Communauté
- GitHub Issues
- Discussions
- Wiki

## 🎉 Résultat

E-audit est une **plateforme complète** pour :

✅ Automatiser des tâches
✅ Analyser des données
✅ Créer des visualisations
✅ Générer des composants UI
✅ Orchestrer des workflows
✅ Intégrer 400+ services

## 🚀 Démarrage Rapide

```bash
# Installation complète
npm install
install-mcp-servers.bat
npm install n8n

# Démarrage
start-all-with-n8n.bat

# Test
node test-mcp-servers.js
node test-jsviz-agent.js
```

## 📝 License

MIT License - Voir LICENSE.txt

## 👥 Contributeurs

- Votre équipe

## 🙏 Remerciements

- Anthropic (Claude)
- LangChain
- n8n
- Shadcn/UI
- D3.js
- Communauté open source

---

**E-audit - La plateforme d'automatisation la plus complète !** 🎉🚀

Agents + MCP + n8n = Automatisation sans limites !
