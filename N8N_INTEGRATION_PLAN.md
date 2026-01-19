# Plan d'Intégration n8n dans E-audit

## Vue d'ensemble

Intégrer n8n comme **Agent Builder visuel** dans E-audit pour créer des workflows d'automatisation avec une interface drag-and-drop.

## Architecture

```
E-audit Desktop
    │
    ├─ Agent Cowork (Python)
    ├─ Agent JS Viz (JavaScript)
    │
    └─ n8n Agent Builder ← NOUVEAU
        ├─ Interface n8n (iframe/webview)
        ├─ Serveur n8n local (port 5678)
        ├─ Nodes personnalisés E-audit
        └─ Intégration avec agents existants
```

## Approche

### Option 1 : n8n Embedded (Recommandé)
- Démarrer n8n en tant que processus local
- Afficher l'interface n8n dans une webview Electron
- Créer des nodes personnalisés pour E-audit
- Intégration complète avec les agents

### Option 2 : n8n Fork Personnalisé
- Forker n8n sur GitHub
- Personnaliser l'interface et les nodes
- Build personnalisé intégré à E-audit
- Plus de contrôle mais plus de maintenance

## Implémentation (Option 1 - Embedded)

### 1. Installation n8n

```bash
npm install n8n
```

### 2. Serveur n8n Local

Créer `server/n8n-server.js` :
- Démarre n8n sur port 5678
- Configure les credentials
- Charge les nodes personnalisés

### 3. Nodes Personnalisés E-audit

Créer des nodes pour :
- **Agent Cowork Node** - Exécuter Python/Bash
- **Agent JS Viz Node** - Générer visualisations
- **MCP Tools Node** - Utiliser les outils MCP
- **Data Analysis Node** - Pandas/NumPy
- **Web Scraping Node** - Playwright/Selenium

### 4. Interface Electron

Ajouter un onglet "Agent Builder" :
- Webview pointant vers http://localhost:5678
- Menu pour créer/éditer des workflows
- Sauvegarde des workflows dans le projet

### 5. Intégration avec Agents

Les workflows n8n peuvent :
- Appeler Agent Cowork via API
- Appeler Agent JS Viz via API
- Utiliser les outils MCP
- Combiner plusieurs agents

## Avantages

✅ **Interface Visuelle** - Drag-and-drop pour créer des workflows
✅ **Réutilisabilité** - Sauvegarder et partager des workflows
✅ **Intégrations** - 400+ nodes n8n existants
✅ **Debugging** - Visualisation de l'exécution
✅ **Scheduling** - Exécution programmée
✅ **Webhooks** - Déclenchement externe

## Nodes Personnalisés à Créer

### 1. E-audit Agent Cowork
- Input: Requête Python/Bash
- Output: Résultat de l'exécution
- Options: Timeout, environnement

### 2. E-audit Agent JS Viz
- Input: Type de visualisation, données
- Output: HTML/TSX généré
- Options: D3.js, Shadcn, dimensions

### 3. E-audit MCP Shadcn
- Input: Type de composant, props
- Output: Code React
- Options: Variant, size, etc.

### 4. E-audit MCP D3
- Input: Type de graphique, données
- Output: HTML D3.js
- Options: Width, height, title

### 5. E-audit Data Analysis
- Input: Fichier CSV/JSON
- Output: Statistiques, graphiques
- Options: Opérations Pandas

### 6. E-audit Web Scraper
- Input: URL, sélecteurs
- Output: Données extraites
- Options: Playwright/Selenium

## Structure des Fichiers

```
server/
  ├─ n8n-server.js          # Serveur n8n local
  └─ n8n-nodes/             # Nodes personnalisés
      ├─ AgentCowork.node.js
      ├─ AgentJSViz.node.js
      ├─ MCPShadcn.node.js
      ├─ MCPD3.node.js
      ├─ DataAnalysis.node.js
      └─ WebScraper.node.js

renderer/
  └─ agent-builder.html     # Interface n8n

workflows/                  # Workflows sauvegardés
  ├─ example-workflow.json
  └─ ...
```

## Exemple de Workflow

```
Trigger (Webhook)
    ↓
E-audit Web Scraper
    ↓
E-audit Data Analysis (Pandas)
    ↓
E-audit Agent JS Viz (D3.js)
    ↓
Email (Send Results)
```

## Installation

```bash
# 1. Installer n8n
npm install n8n

# 2. Créer les nodes personnalisés
# (voir structure ci-dessus)

# 3. Démarrer n8n
node server/n8n-server.js

# 4. Accéder à l'interface
# http://localhost:5678
```

## Configuration

### Variables d'Environnement

```env
N8N_PORT=5678
N8N_HOST=localhost
N8N_BASIC_AUTH_ACTIVE=false
N8N_CUSTOM_EXTENSIONS=./server/n8n-nodes
```

### Credentials

Configurer les credentials pour :
- Agent Cowork (API key)
- Agent JS Viz (API key)
- Services externes

## Sécurité

- n8n s'exécute localement (pas d'exposition externe)
- Authentification optionnelle
- Workflows sauvegardés localement
- Pas de données sensibles dans les workflows

## Prochaines Étapes

### Phase 1 : Setup de Base
1. Installer n8n
2. Créer serveur n8n local
3. Ajouter onglet dans l'interface

### Phase 2 : Nodes Personnalisés
1. Node Agent Cowork
2. Node Agent JS Viz
3. Nodes MCP (Shadcn, D3, Context7)

### Phase 3 : Intégration Avancée
1. Sauvegarde des workflows
2. Exécution programmée
3. Webhooks
4. Partage de workflows

### Phase 4 : Optimisation
1. Interface personnalisée
2. Templates de workflows
3. Marketplace de workflows
4. Documentation

## Estimation

- **Phase 1** : 2-3 heures
- **Phase 2** : 4-6 heures
- **Phase 3** : 3-4 heures
- **Phase 4** : 5-8 heures

**Total** : 14-21 heures de développement

## Alternative : Intégration Légère

Si l'intégration complète est trop complexe, on peut créer un **Agent Builder Simplifié** :

- Interface drag-and-drop custom
- Nodes limités aux agents E-audit
- Pas de dépendance n8n
- Plus léger et plus rapide

## Recommandation

**Commencer par Option 1 (n8n Embedded)** :
- Plus rapide à implémenter
- Profite de l'écosystème n8n
- Peut évoluer vers un fork si nécessaire

Voulez-vous que je commence l'implémentation ?
