# Agent JS Viz - Guide Complet

## Vue d'ensemble

L'Agent JS Viz est un agent LangGraph.js capable de :
- ✅ Exécuter du code JavaScript dans un REPL sécurisé
- ✅ Générer des graphiques D3.js (bar, line, pie, scatter, area)
- ✅ Générer des composants Shadcn/UI (button, card, dialog, form, table, alert)
- ✅ Manipuler des données et créer des visualisations
- ✅ Créer des interfaces utilisateur React

## Installation

```bash
# Installer les dépendances
npm install

# Les dépendances nécessaires :
# - @langchain/core
# - @langchain/langgraph
# - @langchain/openai
# - axios
```

## Utilisation

### Dans l'application E-audit

1. Sélectionnez le provider **Agent JS Viz** dans le menu déroulant
2. Posez votre question ou demande
3. L'agent analysera et générera le code/visualisation approprié

### Exemples de Requêtes

#### 1. Exécution JavaScript

```
Utilisateur: "Calcule la somme de 1 à 100 en JavaScript"

Agent: Exécute du code JavaScript et retourne le résultat
```

#### 2. Graphique D3.js

```
Utilisateur: "Crée un graphique en barres avec les données de ventes"

Agent: Génère un fichier HTML avec un graphique D3.js interactif
```

#### 3. Composant Shadcn/UI

```
Utilisateur: "Crée un formulaire de contact avec nom, email et message"

Agent: Génère un composant React avec Shadcn/UI
```

## Types de Graphiques D3.js

### Bar Chart (Graphique en Barres)
```javascript
// Données requises
[
  { label: 'A', value: 30 },
  { label: 'B', value: 80 },
  { label: 'C', value: 45 }
]
```

### Line Chart (Graphique en Ligne)
```javascript
// Données requises
[
  { value: 30 },
  { value: 80 },
  { value: 45 }
]
```

### Pie Chart (Graphique Circulaire)
```javascript
// Données requises
[
  { label: 'A', value: 30 },
  { label: 'B', value: 50 },
  { label: 'C', value: 20 }
]
```

### Scatter Plot (Nuage de Points)
```javascript
// Données requises
[
  { x: 10, y: 20 },
  { x: 20, y: 40 },
  { x: 30, y: 30 }
]
```

### Area Chart (Graphique en Aires)
```javascript
// Données requises
[
  { value: 30 },
  { value: 80 },
  { value: 45 }
]
```

## Composants Shadcn/UI

### Button
```tsx
<Button variant="default" size="default">
  Click me
</Button>
```

### Card
```tsx
<Card>
  <CardHeader>
    <CardTitle>Title</CardTitle>
    <CardDescription>Description</CardDescription>
  </CardHeader>
  <CardContent>
    <p>Content</p>
  </CardContent>
</Card>
```

### Dialog
```tsx
<Dialog>
  <DialogTrigger asChild>
    <Button>Open</Button>
  </DialogTrigger>
  <DialogContent>
    <DialogHeader>
      <DialogTitle>Title</DialogTitle>
    </DialogHeader>
  </DialogContent>
</Dialog>
```

### Form
```tsx
<form className="space-y-4">
  <div className="space-y-2">
    <Label htmlFor="name">Name</Label>
    <Input id="name" type="text" />
  </div>
  <Button type="submit">Submit</Button>
</form>
```

### Table
```tsx
<Table>
  <TableHeader>
    <TableRow>
      <TableHead>Header 1</TableHead>
      <TableHead>Header 2</TableHead>
    </TableRow>
  </TableHeader>
  <TableBody>
    <TableRow>
      <TableCell>Cell 1</TableCell>
      <TableCell>Cell 2</TableCell>
    </TableRow>
  </TableBody>
</Table>
```

### Alert
```tsx
<Alert variant="default">
  <AlertTitle>Alert</AlertTitle>
  <AlertDescription>Description</AlertDescription>
</Alert>
```

## JavaScript REPL

### Variables Disponibles

Le REPL JavaScript dispose de :
- `console` - Console standard
- `JSON` - Manipulation JSON
- `Math` - Fonctions mathématiques
- `Date` - Manipulation de dates
- `Array`, `Object`, `String`, `Number`, `Boolean` - Types de base
- `save(key, value)` - Sauvegarder un résultat
- `log(...args)` - Logger un message

### Exemples de Code

```javascript
// Calculs mathématiques
const result = Math.sqrt(144);
log('Racine carrée de 144:', result);

// Manipulation de tableaux
const numbers = [1, 2, 3, 4, 5];
const sum = numbers.reduce((a, b) => a + b, 0);
log('Somme:', sum);

// Manipulation d'objets
const data = { name: 'John', age: 30 };
const json = JSON.stringify(data, null, 2);
log('JSON:', json);

// Sauvegarder un résultat
save('myResult', result);
```

## Fichiers de Sortie

Les fichiers générés sont sauvegardés dans le dossier `output/` :

- **Graphiques D3.js** : `output/d3-chart.html`
- **Composants Shadcn** : `output/shadcn-component.tsx`

Vous pouvez ouvrir ces fichiers dans un navigateur (pour D3.js) ou les copier dans votre projet React (pour Shadcn).

## Architecture

### LangGraph Workflow

```
┌─────────────┐
│   Analyze   │ ← Analyse la requête avec LLM
└──────┬──────┘
       │
       ├─────────────┐
       │             │
       ▼             ▼
┌─────────────┐  ┌──────────────┐
│ Execute JS  │  │ Generate D3  │
└──────┬──────┘  └──────┬───────┘
       │                │
       │         ┌──────────────────┐
       │         │ Generate Shadcn  │
       │         └──────┬───────────┘
       │                │
       ▼                ▼
┌──────────────────────────┐
│   Format Response        │
└──────────────────────────┘
```

### Nœuds du Graph

1. **analyze** : Analyse la requête et détermine l'action
2. **execute_js** : Exécute du code JavaScript
3. **generate_d3** : Génère un graphique D3.js
4. **generate_shadcn** : Génère un composant Shadcn/UI
5. **format_response** : Formate la réponse finale

## Configuration

### API Key

L'agent utilise l'API Synthetic (DeepSeek V3.1) par défaut.

Vous pouvez modifier la configuration dans `server/agents/js-viz-agent.js` :

```javascript
const SYNTHETIC_API_KEY = process.env.SYNTHETIC_API_KEY || "votre_clé";
const SYNTHETIC_BASE_URL = "https://api.synthetic.new/openai/v1";
const DEEPSEEK_MODEL = "hf:deepseek-ai/DeepSeek-V3.1";
```

### Timeout

Le REPL JavaScript a un timeout de 30 secondes par défaut.

Modifiez dans `SecureJavaScriptREPL.execute()` :

```javascript
const result = vm.runInContext(code, this.context, {
    timeout: 30000, // 30 secondes
    displayErrors: true
});
```

## Sécurité

### Sandbox JavaScript

Le REPL utilise `vm.createContext()` pour créer un environnement isolé :
- Pas d'accès au système de fichiers
- Pas d'accès au réseau
- Pas d'accès aux modules Node.js
- Timeout de 30 secondes

### Variables Autorisées

Seules les variables explicitement ajoutées au sandbox sont disponibles.

## Exemples Complets

### Exemple 1 : Dashboard avec D3.js

```
Utilisateur: "Crée un dashboard avec un graphique en barres des ventes mensuelles"

Agent:
1. Analyse la requête
2. Génère un graphique D3.js avec des données d'exemple
3. Sauvegarde dans output/d3-chart.html
4. Retourne le code HTML
```

### Exemple 2 : Formulaire de Contact

```
Utilisateur: "Crée un formulaire de contact avec nom, email, téléphone et message"

Agent:
1. Analyse la requête
2. Génère un composant Shadcn/UI avec les champs demandés
3. Sauvegarde dans output/shadcn-component.tsx
4. Retourne le code React
```

### Exemple 3 : Calcul Complexe

```
Utilisateur: "Calcule la moyenne, médiane et écart-type de [10, 20, 30, 40, 50]"

Agent:
1. Analyse la requête
2. Génère et exécute du code JavaScript
3. Retourne les résultats calculés
```

## Dépannage

### L'agent ne répond pas
- Vérifiez que le serveur Node.js est démarré
- Vérifiez les logs dans la console

### Erreur "Module not found"
```bash
npm install
```

### Timeout JavaScript
- Réduisez la complexité du code
- Augmentez le timeout dans la configuration

## Prochaines Étapes

1. **Personnaliser les templates** D3.js et Shadcn
2. **Ajouter plus de types** de graphiques
3. **Intégrer des données réelles** depuis des APIs
4. **Créer des dashboards** interactifs complets

## Ressources

- [D3.js Documentation](https://d3js.org/)
- [Shadcn/UI Documentation](https://ui.shadcn.com/)
- [LangGraph.js Documentation](https://langchain-ai.github.io/langgraphjs/)
- [Node.js VM Documentation](https://nodejs.org/api/vm.html)
