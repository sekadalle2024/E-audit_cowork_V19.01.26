# Vue d'Ensemble des Agents E-audit

E-audit dispose maintenant de **deux agents puissants** basés sur LangGraph, chacun spécialisé dans des domaines différents.

## 🐍 Agent Cowork (Python)

**Provider** : `cowork`  
**Backend** : Python Flask (port 5000)  
**Framework** : LangGraph (Python)

### Capacités

- ✅ **Python REPL** - Exécution de code Python sécurisé
- ✅ **Bash Executor** - Commandes système
- ✅ **Data Analysis** - Pandas, NumPy, Matplotlib
- ✅ **Web Browser** - Playwright, Selenium
- ✅ **HTTP Requests** - requests, httpx
- ✅ **File Manipulation** - Lecture/écriture de fichiers

### Librairies Disponibles

```python
# Data Science
pandas, numpy, matplotlib

# Web Automation
playwright, selenium, requests, httpx

# Fichiers
openpyxl, xlsxwriter, PyPDF2, python-docx

# Autres
json, datetime, beautifulsoup4
```

### Exemples d'Utilisation

```
"Analyse ce fichier CSV et crée un graphique"
"Va sur google.com et cherche Python tutorials"
"Fais une requête GET sur cette API"
"Calcule la moyenne de ces données"
"Exécute cette commande bash"
```

### Documentation

- **Guide complet** : `AGENT_COWORK_GUIDE.md`
- **Outils web** : `py_backend/WEB_TOOLS_GUIDE.md`
- **Installation** : `py_backend/INSTALLATION_BACKEND.md`

---

## 🎨 Agent JS Viz (JavaScript)

**Provider** : `jsviz`  
**Backend** : Node.js (port 3001)  
**Framework** : LangGraph.js

### Capacités

- ✅ **JavaScript REPL** - Exécution de code JavaScript sécurisé
- ✅ **D3.js** - Génération de graphiques interactifs
- ✅ **Shadcn/UI** - Génération de composants React
- ✅ **Visualisations** - 5 types de graphiques
- ✅ **UI Components** - 6 types de composants

### Graphiques D3.js

1. **Bar Chart** - Graphique en barres
2. **Line Chart** - Graphique en ligne
3. **Pie Chart** - Graphique circulaire
4. **Scatter Plot** - Nuage de points
5. **Area Chart** - Graphique en aires

### Composants Shadcn/UI

1. **Button** - Boutons avec variants
2. **Card** - Cartes avec header/content
3. **Dialog** - Modales
4. **Form** - Formulaires
5. **Table** - Tableaux de données
6. **Alert** - Alertes

### Exemples d'Utilisation

```
"Calcule la somme de 1 à 100 en JavaScript"
"Crée un graphique en barres avec les ventes"
"Génère un formulaire de contact"
"Crée un dashboard avec plusieurs graphiques"
"Génère un composant de table avec tri"
```

### Documentation

- **Guide complet** : `JSVIZ_AGENT_GUIDE.md`
- **Résumé** : `JSVIZ_AGENT_SUMMARY.md`
- **Test** : `test-jsviz-agent.js`

---

## 🔄 Comparaison

| Fonctionnalité | Agent Cowork 🐍 | Agent JS Viz 🎨 |
|----------------|-----------------|-----------------|
| **Langage** | Python | JavaScript |
| **REPL** | Python REPL | JavaScript REPL |
| **Data Analysis** | Pandas, NumPy | JavaScript natif |
| **Visualisation** | Matplotlib | D3.js |
| **UI Components** | ❌ | Shadcn/UI ✅ |
| **Web Browser** | Playwright, Selenium ✅ | ❌ |
| **HTTP Requests** | requests, httpx ✅ | ❌ |
| **Bash** | ✅ | ❌ |
| **Fichiers** | Lecture/écriture ✅ | Génération HTML/TSX ✅ |
| **Backend** | Flask (Python) | Node.js |
| **Port** | 5000 | 3001 |

---

## 🚀 Installation

### Agent Cowork (Python)

```bash
# 1. Créer l'environnement conda
cd py_backend
setup-conda-env.bat

# 2. Installer les outils web (optionnel)
install-web-tools.bat

# 3. Démarrer le backend
start-backend.bat
```

### Agent JS Viz (JavaScript)

```bash
# 1. Installer les dépendances
npm install

# Les dépendances sont automatiquement installées :
# - @langchain/core
# - @langchain/langgraph
# - @langchain/openai
```

### Démarrage Complet

```bash
# Arrêter tous les services
stop-all.bat

# Démarrer tous les services
start-all.bat
```

Cela démarre :
1. Backend Python (port 5000)
2. Serveur Node.js (port 3001)
3. Application Electron

---

## 📝 Utilisation

### Dans l'application E-audit

1. **Sélectionnez le provider** dans le menu déroulant :
   - **Agent Cowork** pour Python, data analysis, web automation
   - **Agent JS Viz** pour JavaScript, D3.js, Shadcn/UI

2. **Posez votre question** ou demande

3. **L'agent traite** et retourne le résultat

### Exemples de Workflows

#### Workflow 1 : Analyse de Données

```
1. Agent Cowork : "Charge ce fichier CSV et analyse les données"
2. Agent Cowork : "Crée un graphique Matplotlib"
3. Agent JS Viz : "Crée un graphique D3.js interactif avec ces données"
```

#### Workflow 2 : Web Scraping + Visualisation

```
1. Agent Cowork : "Va sur example.com et récupère les données"
2. Agent Cowork : "Analyse les données avec Pandas"
3. Agent JS Viz : "Crée un dashboard avec plusieurs graphiques"
```

#### Workflow 3 : Prototypage UI

```
1. Agent JS Viz : "Crée un formulaire de contact"
2. Agent JS Viz : "Crée une table de données"
3. Agent JS Viz : "Crée un dashboard complet"
```

---

## 🔧 Configuration

### Variables d'Environnement

Créez un fichier `.env` à la racine :

```env
# Agent Cowork (Python)
COWORK_BACKEND_URL=http://localhost:5000

# Agent JS Viz (JavaScript)
SYNTHETIC_API_KEY=syn_02f6c98cf1e6267ffadb3da50ee16534
```

### Ports

- **Backend Python** : 5000
- **Serveur Node.js** : 3001
- **Application Electron** : Variable

---

## 🧪 Tests

### Tester Agent Cowork

```bash
python test-agent-cowork.py
```

### Tester Agent JS Viz

```bash
node test-jsviz-agent.js
```

### Tester les Outils Web

```bash
python test-web-tools.py
```

---

## 📚 Documentation Complète

### Agent Cowork
- `AGENT_COWORK_GUIDE.md` - Guide complet
- `py_backend/WEB_TOOLS_GUIDE.md` - Outils web
- `py_backend/ARCHITECTURE.md` - Architecture
- `RESUME_WEB_INTEGRATION.md` - Intégration web

### Agent JS Viz
- `JSVIZ_AGENT_GUIDE.md` - Guide complet
- `JSVIZ_AGENT_SUMMARY.md` - Résumé
- `test-jsviz-agent.js` - Script de test

### Général
- `README_PROVIDERS.md` - Tous les providers
- `PROVIDERS_GUIDE.md` - Guide des providers
- `BUILD_GUIDE.md` - Guide de build

---

## 🎯 Cas d'Usage

### Data Science & Analysis
→ **Agent Cowork** avec Pandas, NumPy, Matplotlib

### Web Scraping & Automation
→ **Agent Cowork** avec Playwright, Selenium

### Visualisations Interactives
→ **Agent JS Viz** avec D3.js

### Prototypage UI
→ **Agent JS Viz** avec Shadcn/UI

### Calculs & Scripts
→ **Agent Cowork** (Python) ou **Agent JS Viz** (JavaScript)

### Dashboards
→ **Agent JS Viz** pour l'UI + **Agent Cowork** pour les données

---

## 🔐 Sécurité

### Agent Cowork
- Python REPL sécurisé avec restrictions
- Pas d'accès aux modules système dangereux
- Timeout de 120 secondes

### Agent JS Viz
- JavaScript sandbox avec `vm.createContext()`
- Pas d'accès au système de fichiers
- Pas d'accès au réseau
- Timeout de 30 secondes

---

## 🐛 Dépannage

### Agent Cowork ne répond pas
```bash
# Vérifier que le backend Python est démarré
cd py_backend
start-backend.bat
```

### Agent JS Viz ne répond pas
```bash
# Vérifier que le serveur Node.js est démarré
node server/server.js
```

### Erreur "Module not found"
```bash
# Réinstaller les dépendances
npm install
cd py_backend
pip install -r requirements.txt
```

---

## 🎉 Résultat Final

E-audit dispose maintenant de **deux agents complémentaires** :

1. **Agent Cowork** 🐍
   - Python, data science, web automation
   - Backend Flask sur port 5000

2. **Agent JS Viz** 🎨
   - JavaScript, D3.js, Shadcn/UI
   - Backend Node.js sur port 3001

Ensemble, ils offrent une **plateforme complète** pour :
- ✅ Analyse de données
- ✅ Visualisations interactives
- ✅ Automatisation web
- ✅ Prototypage UI
- ✅ Calculs et scripts
- ✅ Dashboards complets

**C'est un véritable assistant d'automatisation polyvalent !** 🚀
