# 🤖 Agent Cowork - Guide Complet

## Vue d'ensemble

L'Agent Cowork est un agent intelligent capable d'exécuter du code Python et des commandes système de manière sécurisée. Il combine:
- **Python REPL sécurisé** avec pandas, numpy, openpyxl, xlsxwriter, pandasql
- **Bash Executor** pour manipuler le système
- **LLM Gemini** pour analyser les requêtes et générer du code

## Architecture

```
Frontend (Electron)
    ↓
Provider Cowork (Node.js)
    ↓ HTTP/REST
Backend Python (FastAPI)
    ↓
Agent Cowork
    ├── Python REPL Sécurisé
    ├── Bash Executor
    └── LLM Gemini (analyse)
```

## Sécurité

### Python REPL Sécurisé

L'agent utilise un REPL Python avec restrictions:

**✅ Autorisé:**
- pandas, numpy, openpyxl, xlsxwriter, pandasql
- json, datetime
- Calculs et manipulations de données
- Génération de graphiques (via matplotlib si ajouté)

**❌ Interdit:**
- `os.system`, `subprocess`
- `eval`, `exec`, `__import__`
- `open` (accès fichiers restreint)
- `compile`

### Bash Executor

Commandes système avec liste noire:
- `rm -rf /`, `format`, `shutdown`, `reboot`
- `mkfs`, `dd if=`
- Autres commandes dangereuses

## Utilisation

### 1. Depuis le Frontend

Sélectionnez "Agent Cowork" dans la liste des providers:

```javascript
// L'agent est automatiquement disponible dans le sélecteur
// Sélectionnez "cowork" dans l'interface
```

### 2. Exemples de Requêtes

#### Analyse de données
```
Analyse ce fichier Excel et montre-moi les statistiques descriptives
```

#### Manipulation de données
```
Charge le fichier data.xlsx, filtre les lignes où le montant > 1000, 
et calcule la somme par catégorie
```

#### Requêtes SQL sur DataFrames
```
Utilise pandasql pour faire un SELECT * FROM df WHERE age > 30
```

#### Commandes système
```
Liste les fichiers du dossier Documents et montre leur taille
```

#### Combinaison Python + Bash
```
Crée un fichier Excel avec les données suivantes, puis copie-le dans le dossier backup
```

### 3. API Directe

#### Endpoint principal
```http
POST http://localhost:5000/agent-cowork/process
Content-Type: application/json

{
  "request": "Analyse ce DataFrame et montre les statistiques",
  "context": {
    "df": {...}
  }
}
```

#### Exécution Python directe
```http
POST http://localhost:5000/agent-cowork/execute-python
Content-Type: application/json

{
  "code": "import pandas as pd\ndf = pd.DataFrame({'a': [1,2,3]})\nprint(df.describe())"
}
```

#### Statut de l'agent
```http
GET http://localhost:5000/agent-cowork/status
```

#### Test
```http
GET http://localhost:5000/agent-cowork/test
```

## Librairies Disponibles

### Toujours disponibles
- **pandas** - Manipulation de données
- **numpy** - Calculs numériques
- **json** - Traitement JSON
- **datetime** - Dates et heures

### Optionnelles (si installées)
- **openpyxl** - Lecture/écriture Excel (.xlsx)
- **xlsxwriter** - Écriture Excel avancée
- **pandasql** - Requêtes SQL sur DataFrames

## Exemples Complets

### Exemple 1: Analyse de fichier Excel

**Requête:**
```
Charge le fichier ventes.xlsx, calcule le total par mois, 
et montre les 5 meilleurs mois
```

**Code généré:**
```python
import pandas as pd

# Charger le fichier
df = pd.read_excel('ventes.xlsx')

# Convertir la colonne date
df['date'] = pd.to_datetime(df['date'])

# Extraire le mois
df['mois'] = df['date'].dt.to_period('M')

# Grouper par mois et calculer le total
total_par_mois = df.groupby('mois')['montant'].sum()

# Top 5
top5 = total_par_mois.nlargest(5)

print(top5)
```

### Exemple 2: Requête SQL sur DataFrame

**Requête:**
```
Utilise SQL pour sélectionner les clients avec un montant total > 5000
```

**Code généré:**
```python
import pandas as pd
from pandasql import sqldf

# Supposons que df existe déjà
query = """
SELECT client, SUM(montant) as total
FROM df
GROUP BY client
HAVING total > 5000
ORDER BY total DESC
"""

result = sqldf(query, locals())
print(result)
```

### Exemple 3: Création de fichier Excel

**Requête:**
```
Crée un fichier Excel avec 3 feuilles: ventes, clients, produits
```

**Code généré:**
```python
import pandas as pd

# Créer les DataFrames
ventes = pd.DataFrame({
    'id': [1, 2, 3],
    'montant': [100, 200, 150]
})

clients = pd.DataFrame({
    'id': [1, 2],
    'nom': ['Client A', 'Client B']
})

produits = pd.DataFrame({
    'id': [1, 2, 3],
    'nom': ['Produit X', 'Produit Y', 'Produit Z']
})

# Écrire dans Excel
with pd.ExcelWriter('rapport.xlsx') as writer:
    ventes.to_excel(writer, sheet_name='Ventes', index=False)
    clients.to_excel(writer, sheet_name='Clients', index=False)
    produits.to_excel(writer, sheet_name='Produits', index=False)

print("✅ Fichier rapport.xlsx créé avec succès")
```

### Exemple 4: Commandes système

**Requête:**
```
Liste les fichiers .xlsx dans le dossier courant et montre leur taille
```

**Commandes Bash:**
```bash
# Windows
dir *.xlsx

# Linux/Mac
ls -lh *.xlsx
```

## Configuration

### Variables d'environnement

Créez `.env` dans `py_backend/`:

```env
# Backend URL (optionnel)
COWORK_BACKEND_URL=http://localhost:5000

# Google AI Studio (déjà configuré avec 5 clés)
GOOGLE_API_KEY=votre_cle_api
```

### Ajouter des librairies

Pour ajouter des librairies Python:

1. Activer l'environnement:
```bash
conda activate eaudit-backend
```

2. Installer la librairie:
```bash
pip install nom_librairie
```

3. Ajouter dans `agent_cowork.py`:
```python
try:
    import ma_librairie
    MA_LIBRAIRIE_AVAILABLE = True
except ImportError:
    MA_LIBRAIRIE_AVAILABLE = False

# Dans __init__ de SecurePythonREPL:
if MA_LIBRAIRIE_AVAILABLE:
    import ma_librairie
    self.globals_dict['ma_librairie'] = ma_librairie
```

## Démarrage

### Option 1: Script automatique (Recommandé)
```bash
start-all.bat
```

Démarre automatiquement:
- Backend Python (port 5000)
- Serveur Node.js (port 3001)
- Application Electron

### Option 2: Manuel

**Terminal 1 - Backend Python:**
```bash
cd py_backend
conda activate eaudit-backend
python main.py --host 0.0.0.0 --port 5000
```

**Terminal 2 - Serveur Node.js:**
```bash
cd server
npm start
```

**Terminal 3 - Application Electron:**
```bash
npm start
```

### Arrêt
```bash
stop-all.bat
```

## Tests

### Test de l'agent
```bash
curl http://localhost:5000/agent-cowork/test
```

### Test Python REPL
```bash
curl -X POST http://localhost:5000/agent-cowork/execute-python \
  -H "Content-Type: application/json" \
  -d '{"code": "print(\"Hello from Agent Cowork!\"); 2 + 2"}'
```

### Test depuis le frontend
1. Démarrer l'application
2. Sélectionner "Agent Cowork" dans les providers
3. Envoyer une requête: "Calcule 2 + 2 et montre le résultat"

## Dépannage

### Backend non accessible
```
❌ Backend Python non accessible
```

**Solution:**
1. Vérifier que le backend est démarré: `cd py_backend && start-backend.bat`
2. Tester: `curl http://localhost:5000/agent-cowork/status`
3. Vérifier les logs du backend

### Erreur d'exécution Python
```
❌ Erreur de sécurité: 'os.system' n'est pas autorisé
```

**Solution:**
C'est normal, certaines fonctions sont interdites pour la sécurité.
Utilisez les alternatives autorisées (pandas, numpy, etc.)

### Librairie non disponible
```
⚠️ openpyxl non disponible
```

**Solution:**
```bash
conda activate eaudit-backend
pip install openpyxl
```

## Limitations

### Sécurité
- Pas d'accès direct au système de fichiers (sauf via bash autorisé)
- Pas d'exécution de code arbitraire dangereux
- Timeout de 2 minutes par requête

### Performance
- Les requêtes complexes peuvent prendre du temps
- Le LLM peut prendre 10-30 secondes pour analyser
- L'exécution Python est rapide (<1 seconde généralement)

### Fonctionnalités
- Pas de streaming en temps réel (pour l'instant)
- Pas de persistance des variables entre requêtes
- Pas d'accès aux fichiers uploadés automatiquement

## Prochaines Améliorations

- [ ] Sandbox Docker pour isolation complète
- [ ] Persistance des variables entre requêtes
- [ ] Upload de fichiers direct dans l'agent
- [ ] Streaming des résultats en temps réel
- [ ] Graphiques matplotlib intégrés
- [ ] Support de plus de librairies (scikit-learn, etc.)
- [ ] Historique des exécutions
- [ ] Export des résultats en PDF/Excel

## Support

Pour toute question:
1. Consulter la documentation: http://localhost:5000/docs
2. Tester l'agent: http://localhost:5000/agent-cowork/test
3. Vérifier les logs du backend
4. Consulter `py_backend/agent_cowork.py`

## Exemples d'Utilisation Avancés

### Analyse financière
```
Charge le fichier balance.xlsx, calcule les ratios financiers 
(liquidité, solvabilité, rentabilité) et génère un rapport
```

### Détection d'anomalies
```
Analyse les transactions et détecte les valeurs aberrantes 
en utilisant la méthode IQR
```

### Consolidation de données
```
Charge tous les fichiers Excel du dossier data/, 
consolide-les en un seul DataFrame, et exporte le résultat
```

### Requêtes SQL complexes
```
Utilise SQL pour faire une jointure entre les tables ventes et clients,
calcule le CA par client, et montre le top 10
```
