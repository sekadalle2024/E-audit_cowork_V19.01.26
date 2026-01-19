# Guide d'Installation n8n Agent Builder

## Vue d'ensemble

L'Agent Builder permet de créer des workflows d'automatisation visuels en combinant les agents E-audit avec l'interface drag-and-drop de n8n.

## Installation

### 1. Installer n8n

```bash
npm install n8n
```

### 2. Vérifier l'installation

```bash
npx n8n --version
```

### 3. Structure créée

```
server/
  ├─ n8n-server.js          # Serveur n8n local
  └─ n8n-nodes/             # Nodes personnalisés
      ├─ AgentCowork.node.js
      └─ AgentJSViz.node.js

renderer/
  └─ agent-builder.html     # Interface n8n

workflows/                  # Workflows sauvegardés (créé automatiquement)
```

## Démarrage

### Option 1 : Démarrage Manuel

```bash
# Terminal 1 - Backend Python
cd py_backend
start-backend.bat

# Terminal 2 - Serveur Node.js
node server/server.js

# Terminal 3 - n8n
node server/n8n-server.js

# Terminal 4 - Application Electron
npm start
```

### Option 2 : Script Automatique (À créer)

```bash
start-all-with-n8n.bat
```

## Accès à l'Agent Builder

### Dans l'application E-audit

1. Cliquez sur le bouton **"Agent Builder"** dans la barre latérale
2. L'interface n8n s'ouvre dans une webview
3. Créez vos workflows !

### Dans le navigateur

Accédez directement à : http://localhost:5678

## Nodes Personnalisés E-audit

### 1. Agent Cowork

**Utilisation** :
- Exécute du code Python ou Bash
- Analyse de données avec Pandas
- Web scraping avec Playwright

**Paramètres** :
- `Backend URL` : URL du backend Python (défaut: http://localhost:5000)
- `Request` : Requête à envoyer à l'agent
- `Context` : Contexte additionnel (JSON)
- `Timeout` : Timeout en ms (défaut: 120000)

**Exemple** :
```
Request: "Calcule la somme de 1 à 100"
Output: { success: true, python_output: "5050", ... }
```

### 2. Agent JS Viz

**Utilisation** :
- Génère des graphiques D3.js
- Crée des composants Shadcn/UI
- Exécute du JavaScript

**Paramètres** :
- `Request` : Requête à envoyer à l'agent
- `Output Type` : Type de sortie (full, d3, shadcn, js)

**Exemple** :
```
Request: "Crée un graphique en barres"
Output Type: d3
Output: { d3Chart: "<html>...</html>" }
```

## Exemples de Workflows

### Workflow 1 : Analyse de Données

```
Webhook Trigger
    ↓
HTTP Request (Récupérer CSV)
    ↓
Agent Cowork (Analyser avec Pandas)
    ↓
Agent JS Viz (Créer graphique D3.js)
    ↓
Email (Envoyer résultats)
```

### Workflow 2 : Web Scraping

```
Schedule Trigger (Tous les jours)
    ↓
Agent Cowork (Scraper avec Playwright)
    ↓
Agent Cowork (Analyser données)
    ↓
Agent JS Viz (Dashboard)
    ↓
Slack (Notification)
```

### Workflow 3 : Génération de Rapports

```
Webhook Trigger
    ↓
Agent Cowork (Récupérer données DB)
    ↓
Agent Cowork (Calculer statistiques)
    ↓
Agent JS Viz (Créer visualisations)
    ↓
Agent JS Viz (Créer composants UI)
    ↓
HTTP Request (Envoyer au frontend)
```

## Configuration Avancée

### Variables d'Environnement

Créez un fichier `.env` :

```env
# n8n
N8N_PORT=5678
N8N_HOST=localhost
N8N_BASIC_AUTH_ACTIVE=false
N8N_CUSTOM_EXTENSIONS=./server/n8n-nodes

# Agent Cowork
COWORK_BACKEND_URL=http://localhost:5000

# Agent JS Viz
SYNTHETIC_API_KEY=syn_02f6c98cf1e6267ffadb3da50ee16534
```

### Authentification n8n (Optionnel)

Pour activer l'authentification :

```env
N8N_BASIC_AUTH_ACTIVE=true
N8N_BASIC_AUTH_USER=admin
N8N_BASIC_AUTH_PASSWORD=votre_mot_de_passe
```

### Sauvegarde des Workflows

Les workflows sont sauvegardés automatiquement dans :
- **Dossier** : `~/.n8n/workflows/`
- **Format** : JSON

Pour sauvegarder dans le projet :

```bash
# Copier les workflows
cp -r ~/.n8n/workflows/ ./workflows/
```

## Dépannage

### n8n ne démarre pas

```bash
# Vérifier l'installation
npx n8n --version

# Réinstaller si nécessaire
npm install n8n
```

### Nodes personnalisés non visibles

```bash
# Vérifier la variable d'environnement
echo $N8N_CUSTOM_EXTENSIONS

# Doit pointer vers : ./server/n8n-nodes
```

### Agent Cowork ne répond pas

```bash
# Vérifier que le backend Python est démarré
curl http://localhost:5000/health

# Démarrer si nécessaire
cd py_backend
start-backend.bat
```

### Agent JS Viz ne répond pas

```bash
# Vérifier que le serveur Node.js est démarré
curl http://localhost:3001/api/health

# Démarrer si nécessaire
node server/server.js
```

### Webview ne charge pas

1. Vérifiez que n8n est démarré : http://localhost:5678
2. Actualisez la page (bouton "Actualiser")
3. Ouvrez dans le navigateur (bouton "Ouvrir dans le navigateur")

## Utilisation

### Créer un Workflow

1. Ouvrez l'Agent Builder
2. Cliquez sur "New Workflow"
3. Glissez-déposez les nodes
4. Configurez les paramètres
5. Connectez les nodes
6. Testez avec "Execute Workflow"
7. Sauvegardez

### Utiliser les Nodes E-audit

1. Dans la palette de gauche, cherchez "E-audit"
2. Glissez le node dans le canvas
3. Configurez les paramètres
4. Connectez à d'autres nodes
5. Testez

### Déboguer un Workflow

1. Cliquez sur "Execute Workflow"
2. Regardez les résultats de chaque node
3. Vérifiez les erreurs dans les logs
4. Ajustez les paramètres
5. Retestez

## Exemples de Code

### Node Agent Cowork - Analyse CSV

```json
{
  "backendUrl": "http://localhost:5000",
  "request": "Analyse ce fichier CSV et calcule les statistiques",
  "context": {
    "csv_data": "{{ $json.data }}"
  },
  "timeout": 120000
}
```

### Node Agent JS Viz - Graphique

```json
{
  "request": "Crée un graphique en barres avec ces données: {{ $json.data }}",
  "outputType": "d3"
}
```

## Ressources

### Documentation
- [n8n Documentation](https://docs.n8n.io/)
- [n8n Nodes](https://docs.n8n.io/integrations/builtin/core-nodes/)
- [n8n Custom Nodes](https://docs.n8n.io/integrations/creating-nodes/)

### Communauté
- [n8n Community](https://community.n8n.io/)
- [n8n GitHub](https://github.com/n8n-io/n8n)

### E-audit
- `AGENTS_OVERVIEW.md` - Vue d'ensemble des agents
- `MCP_SERVERS_GUIDE.md` - Guide des serveurs MCP
- `N8N_INTEGRATION_PLAN.md` - Plan d'intégration

## Prochaines Étapes

### Court terme
- [ ] Créer plus de nodes personnalisés
- [ ] Ajouter des templates de workflows
- [ ] Améliorer l'interface

### Moyen terme
- [ ] Marketplace de workflows
- [ ] Partage de workflows
- [ ] Intégration avec plus de services

### Long terme
- [ ] Fork personnalisé de n8n
- [ ] Interface custom
- [ ] Nodes avancés

## Support

Pour toute question :
1. Consultez ce guide
2. Vérifiez les logs de n8n
3. Testez les agents individuellement
4. Consultez la documentation n8n

---

**L'Agent Builder transforme E-audit en une plateforme d'automatisation visuelle complète !** 🚀
