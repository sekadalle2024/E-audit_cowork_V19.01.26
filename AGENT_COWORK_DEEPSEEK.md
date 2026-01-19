# Agent Cowork - Configuration DeepSeek V3.1

## Modifications Effectuées

### 1. Configuration API Synthetic

**Fichier**: `py_backend/agent_cowork.py`

```python
# Configuration
SYNTHETIC_API_KEY = "syn_02f6c98cf1e6267ffadb3da50ee16534"
SYNTHETIC_BASE_URL = "https://api.synthetic.new/openai/v1"
DEEPSEEK_MODEL = "hf:deepseek-ai/DeepSeek-V3.1"
```

### 2. Changement de LLM

**Avant**: Google Gemini 2.0 Flash (désactivé)  
**Après**: DeepSeek V3.1 via Synthetic API

```python
from langchain_openai import ChatOpenAI

self.llm = ChatOpenAI(
    model=DEEPSEEK_MODEL,
    api_key=SYNTHETIC_API_KEY,
    base_url=SYNTHETIC_BASE_URL,
    temperature=0.2
)
```

### 3. Installation de langchain-openai

```bash
conda activate eaudit-backend
pip install langchain-openai
```

**Packages installés**:
- langchain-openai 1.1.7
- openai 2.15.0
- tiktoken 0.12.0
- jiter 0.12.0
- regex 2026.1.15

## Test de l'Agent

### Statut Actuel

```bash
GET http://localhost:5000/agent-cowork/status

Response:
{
  "agent": "Cowork",
  "status": "ready",
  "llm_available": false,  # ⚠️ À vérifier
  "bash_available": true,
  "libraries": {
    "pandas": true,
    "numpy": true,
    "openpyxl": true,
    "xlsxwriter": false,
    "pandasql": false
  }
}
```

### Test de Requête

Dans l'interface E-audit:
1. Sélectionner "Agent Cowork"
2. Envoyer: "Calcule 2 + 2"
3. Vérifier la réponse

## Dépannage

### Si llm_available = false

1. **Vérifier les imports**:
   ```python
   from langchain_openai import ChatOpenAI
   ```

2. **Vérifier l'installation**:
   ```bash
   conda activate eaudit-backend
   pip list | grep langchain-openai
   ```

3. **Vérifier les logs du backend**:
   - Chercher les erreurs d'import
   - Vérifier la connexion à l'API Synthetic

### Si l'agent ne répond pas

1. **Vérifier l'API Synthetic**:
   ```bash
   curl -X POST https://api.synthetic.new/openai/v1/chat/completions \
     -H "Authorization: Bearer syn_02f6c98cf1e6267ffadb3da50ee16534" \
     -H "Content-Type: application/json" \
     -d '{"model": "hf:deepseek-ai/DeepSeek-V3.1", "messages": [{"role": "user", "content": "Hello"}]}'
   ```

2. **Vérifier les logs du serveur Node.js**:
   - Process ID: 9
   - Chercher les erreurs de connexion

3. **Redémarrer tous les services**:
   ```bash
   .\stop-all.bat
   .\start-all.bat
   ```

## Alternative: Utiliser Gemini 1.5 Flash

Si DeepSeek ne fonctionne pas, revenir à Gemini 1.5 Flash:

```python
from langchain_google_genai import ChatGoogleGenerativeAI

GEMINI_API_KEYS = [
    "AIzaSyCR-LFkvj--6UtTz7_-HSnN2n9WE6b23k8",
    "AIzaSyB9Pu_TIfo9XrkRrwSrqco-1fCZeBSqQc0",
    "AIzaSyAC97qhhLcVytQ6H9KnnP3ILEmjCwjomuM",
    "AIzaSyAOuno4__FJ-2uh-q1rvjZ5PrSJZqCfhMw",
    "AIzaSyA5k_hX5-gwC1drguyJY_S-c00RbDVIf9w",
]

self.llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    google_api_key=get_next_api_key(),
    temperature=0.2
)
```

## Prochaines Étapes

1. ✅ Configuration DeepSeek V3.1 appliquée
2. ✅ langchain-openai installé
3. ✅ Backend redémarré
4. ⚠️ Vérifier pourquoi llm_available = false
5. 🔄 Tester l'agent dans l'interface
6. 🔄 Ajuster la configuration si nécessaire

## Notes

- DeepSeek V3.1 est un modèle puissant pour le raisonnement
- L'API Synthetic permet d'accéder à plusieurs modèles via une interface OpenAI-compatible
- La clé API Synthetic est déjà configurée et fonctionnelle
- Le backend Python doit être redémarré après chaque modification

---

**Dernière mise à jour**: 19 janvier 2026, 11:00
