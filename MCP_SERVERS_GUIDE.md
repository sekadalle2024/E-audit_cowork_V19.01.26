# Guide des Serveurs MCP pour E-audit

## Vue d'ensemble

E-audit intègre maintenant **3 serveurs MCP (Model Context Protocol)** pour enrichir les capacités de l'Agent JS Viz :

1. **Shadcn MCP Server** - Génération de composants Shadcn/UI
2. **D3.js MCP Server** - Génération de visualisations D3.js
3. **Context7 MCP Server** - Recherche de documentation et exemples

## 🎨 Shadcn MCP Server

### Outils Disponibles

#### 1. shadcn_button
Génère un composant Button Shadcn/UI

**Paramètres** :
- `text` (string, requis) - Texte du bouton
- `variant` (string) - Variant : default, destructive, outline, secondary, ghost, link
- `size` (string) - Taille : default, sm, lg, icon

**Exemple** :
```json
{
  "text": "Click me",
  "variant": "default",
  "size": "default"
}
```

#### 2. shadcn_card
Génère un composant Card Shadcn/UI

**Paramètres** :
- `title` (string, requis) - Titre de la carte
- `description` (string) - Description
- `content` (string) - Contenu
- `footer` (string) - Footer

#### 3. shadcn_form
Génère un composant Form Shadcn/UI

**Paramètres** :
- `fields` (array, requis) - Liste des champs
  - `name` (string) - Nom du champ
  - `label` (string) - Label
  - `type` (string) - Type (text, email, password, etc.)
  - `placeholder` (string) - Placeholder

**Exemple** :
```json
{
  "fields": [
    {
      "name": "email",
      "label": "Email",
      "type": "email",
      "placeholder": "your@email.com"
    },
    {
      "name": "password",
      "label": "Password",
      "type": "password"
    }
  ]
}
```

#### 4. shadcn_table
Génère un composant Table Shadcn/UI

**Paramètres** :
- `headers` (array, requis) - En-têtes de colonnes
- `rows` (array, requis) - Lignes de données

**Exemple** :
```json
{
  "headers": ["Name", "Email", "Role"],
  "rows": [
    ["John Doe", "john@example.com", "Admin"],
    ["Jane Smith", "jane@example.com", "User"]
  ]
}
```

#### 5. shadcn_dialog
Génère un composant Dialog Shadcn/UI

**Paramètres** :
- `title` (string, requis) - Titre du dialog
- `description` (string) - Description
- `triggerText` (string) - Texte du bouton trigger

#### 6. shadcn_alert
Génère un composant Alert Shadcn/UI

**Paramètres** :
- `title` (string, requis) - Titre de l'alerte
- `description` (string) - Description
- `variant` (string) - Variant : default, destructive

---

## 📊 D3.js MCP Server

### Outils Disponibles

#### 1. d3_bar_chart
Génère un graphique en barres D3.js

**Paramètres** :
- `data` (array, requis) - Données du graphique
  - `label` (string) - Label de la barre
  - `value` (number) - Valeur
- `width` (number) - Largeur (défaut: 800)
- `height` (number) - Hauteur (défaut: 400)
- `title` (string) - Titre du graphique

**Exemple** :
```json
{
  "data": [
    { "label": "A", "value": 30 },
    { "label": "B", "value": 80 },
    { "label": "C", "value": 45 }
  ],
  "width": 800,
  "height": 400,
  "title": "Ventes par Catégorie"
}
```

#### 2. d3_line_chart
Génère un graphique en ligne D3.js

**Paramètres** :
- `data` (array, requis) - Données du graphique
  - `x` (number) - Coordonnée X
  - `y` (number) - Coordonnée Y
- `width`, `height`, `title` - Comme bar_chart

**Exemple** :
```json
{
  "data": [
    { "x": 0, "y": 10 },
    { "x": 1, "y": 20 },
    { "x": 2, "y": 15 }
  ],
  "title": "Évolution des Ventes"
}
```

#### 3. d3_pie_chart
Génère un graphique circulaire D3.js

**Paramètres** :
- `data` (array, requis) - Données du graphique
  - `label` (string) - Label de la section
  - `value` (number) - Valeur
- `width`, `height`, `title`

#### 4. d3_scatter_plot
Génère un nuage de points D3.js

**Paramètres** :
- `data` (array, requis) - Données du graphique
  - `x` (number) - Coordonnée X
  - `y` (number) - Coordonnée Y
  - `label` (string) - Label du point

#### 5. d3_area_chart
Génère un graphique en aires D3.js

**Paramètres** :
- Identique à `d3_line_chart`

---

## 📚 Context7 MCP Server

### Outils Disponibles

#### 1. context7_search_docs
Recherche dans la documentation

**Paramètres** :
- `query` (string, requis) - Requête de recherche
- `library` (string) - Librairie : react, d3, shadcn, typescript, javascript, css

**Exemple** :
```json
{
  "query": "useState",
  "library": "react"
}
```

**Résultat** :
```
**useState**
Hook React pour gérer l'état local

Exemple:
```jsx
import { useState } from 'react';

function Counter() {
  const [count, setCount] = useState(0);
  return <button onClick={() => setCount(count + 1)}>{count}</button>;
}
```

Documentation: https://react.dev/reference/react/useState
```

#### 2. context7_get_component_example
Obtient un exemple de composant

**Paramètres** :
- `component` (string, requis) - Nom du composant
- `library` (string) - Librairie : react, shadcn

**Exemple** :
```json
{
  "component": "button",
  "library": "shadcn"
}
```

#### 3. context7_get_api_reference
Obtient la référence API

**Paramètres** :
- `api` (string, requis) - Nom de l'API
- `library` (string) - Librairie

**Exemple** :
```json
{
  "api": "scaleLinear",
  "library": "d3"
}
```

---

## 🚀 Installation

### 1. Installer les dépendances

```bash
# Dépendances principales
npm install

# Dépendances MCP
cd server/mcp
npm install
cd ../..
```

### 2. Configuration

Le fichier `.kiro/settings/mcp.json` est déjà configuré avec les 3 serveurs.

### 3. Démarrage

Les serveurs MCP démarrent automatiquement avec l'application :

```bash
start-all.bat
```

---

## 📝 Utilisation

### Dans l'Agent JS Viz

L'agent peut maintenant utiliser les outils MCP automatiquement :

**Exemple 1 - Génération de composant** :
```
Utilisateur: "Crée un bouton destructive avec le texte Delete"

Agent: Utilise shadcn_button avec variant="destructive"
```

**Exemple 2 - Graphique D3.js** :
```
Utilisateur: "Crée un graphique en barres avec les ventes"

Agent: Utilise d3_bar_chart avec les données
```

**Exemple 3 - Recherche de documentation** :
```
Utilisateur: "Comment utiliser useEffect en React?"

Agent: Utilise context7_search_docs avec query="useEffect"
```

### Appel Direct des Outils

Vous pouvez aussi appeler les outils directement :

```javascript
// Dans l'agent JS Viz
const result = await mcpClient.callTool('shadcn_button', {
  text: 'Click me',
  variant: 'default'
});
```

---

## 🔧 Configuration Avancée

### Désactiver un Serveur

Dans `.kiro/settings/mcp.json` :

```json
{
  "mcpServers": {
    "shadcn": {
      "disabled": true  // Désactive le serveur
    }
  }
}
```

### Auto-Approve

Les outils listés dans `autoApprove` sont exécutés automatiquement sans confirmation :

```json
{
  "autoApprove": [
    "shadcn_button",
    "d3_bar_chart"
  ]
}
```

### Variables d'Environnement

Ajoutez des variables d'environnement si nécessaire :

```json
{
  "mcpServers": {
    "shadcn": {
      "env": {
        "DEBUG": "true"
      }
    }
  }
}
```

---

## 🧪 Tests

### Tester un Serveur MCP

```bash
# Tester Shadcn
cd server/mcp
node shadcn-mcp-server.js

# Tester D3.js
node d3-mcp-server.js

# Tester Context7
node context7-mcp-server.js
```

### Tester avec l'Agent

```bash
node test-jsviz-agent.js
```

---

## 📚 Base de Connaissances Context7

### React
- useState
- useEffect
- useContext
- useReducer
- useMemo
- useCallback

### D3.js
- select
- scaleLinear
- scaleBand
- line
- area
- pie
- arc

### Shadcn/UI
- button
- card
- form
- table
- dialog
- alert
- input
- label

---

## 🔐 Sécurité

### Isolation
- Chaque serveur MCP s'exécute dans son propre processus
- Communication via stdio (stdin/stdout)
- Pas d'accès réseau direct

### Validation
- Tous les paramètres sont validés via JSON Schema
- Erreurs gérées et retournées proprement

---

## 🐛 Dépannage

### Serveur ne démarre pas

```bash
# Vérifier les logs
node server/mcp/shadcn-mcp-server.js
```

### Outil non trouvé

Vérifiez que le serveur est activé dans `.kiro/settings/mcp.json` :

```json
{
  "disabled": false
}
```

### Erreur de dépendances

```bash
cd server/mcp
npm install
```

---

## 📖 Ressources

### Documentation Officielle
- [MCP Protocol](https://modelcontextprotocol.io/)
- [Shadcn/UI](https://ui.shadcn.com/)
- [D3.js](https://d3js.org/)
- [React](https://react.dev/)

### Exemples
- `server/mcp/shadcn-mcp-server.js` - Code source Shadcn
- `server/mcp/d3-mcp-server.js` - Code source D3.js
- `server/mcp/context7-mcp-server.js` - Code source Context7

---

## 🎉 Résultat

L'Agent JS Viz dispose maintenant de **17 outils MCP** :

**Shadcn** (6 outils) :
- shadcn_button
- shadcn_card
- shadcn_form
- shadcn_table
- shadcn_dialog
- shadcn_alert

**D3.js** (5 outils) :
- d3_bar_chart
- d3_line_chart
- d3_pie_chart
- d3_scatter_plot
- d3_area_chart

**Context7** (3 outils) :
- context7_search_docs
- context7_get_component_example
- context7_get_api_reference

**3 serveurs MCP** + **JavaScript REPL** + **LangGraph** = **Agent JS Viz ultra-puissant** ! 🚀
