# Configuration Synthetic AI

## Vue d'ensemble

Synthetic AI est un provider qui offre un accès unifié à plusieurs modèles d'IA (GPT-4, Claude, etc.) via une API compatible OpenAI.

## Avantages

✅ **Accès à GPT-4o** et autres modèles OpenAI  
✅ **Accès à Claude 3.5** via la même API  
✅ **API compatible OpenAI** - facile à intégrer  
✅ **Un seul endpoint** pour plusieurs providers  
✅ **Streaming en temps réel**  

## Configuration

### Fichier .env

```env
# Synthetic AI (OpenAI-compatible API)
SYNTHETIC_API_KEY=syn_02f6c98cf1e6267ffadb3da50ee16534
SYNTHETIC_BASE_URL=https://api.synthetic.new/openai/v1
```

### Paramètres

- **SYNTHETIC_API_KEY** : Votre clé API Synthetic (déjà configurée)
- **SYNTHETIC_BASE_URL** : URL de l'API (par défaut : https://api.synthetic.new/openai/v1)

## Modèles disponibles

### Modèles OpenAI
- **gpt-4o** : Dernière version GPT-4 optimisée (par défaut)
- **gpt-4o-mini** : Version plus rapide et économique
- **gpt-4-turbo** : Haute performance
- **gpt-3.5-turbo** : Rapide et efficace

### Modèles Claude (via Synthetic)
- **claude-3-5-sonnet-20241022** : Claude 3.5 Sonnet
- **claude-3-5-haiku-20241022** : Claude 3.5 Haiku

## Utilisation

1. Sélectionnez "Synthetic" dans le menu déroulant des providers
2. Choisissez un modèle (GPT-4o recommandé)
3. Commencez à chatter !

## Comparaison avec les autres providers

| Caractéristique | Synthetic | Claude Direct | Google AI |
|----------------|-----------|---------------|-----------|
| **Modèles GPT** | ✅ | ❌ | ❌ |
| **Modèles Claude** | ✅ | ✅ | ❌ |
| **Modèles Gemini** | ❌ | ❌ | ✅ |
| **API unique** | ✅ | ❌ | ❌ |
| **Coût** | 💰💰 | 💰💰💰 | 💰 |

## Avantages de Synthetic

### 1. Accès unifié
Un seul provider pour accéder à GPT-4 et Claude sans changer de configuration.

### 2. Compatible OpenAI
Si vous connaissez l'API OpenAI, vous connaissez déjà Synthetic.

### 3. Flexibilité
Changez de modèle facilement sans reconfigurer l'application.

## Cas d'usage

### Pour GPT-4
→ Utilisez **gpt-4o** pour les tâches complexes nécessitant GPT-4

### Pour Claude via Synthetic
→ Utilisez **claude-3-5-sonnet-20241022** si vous voulez Claude sans clé Anthropic

### Pour des réponses rapides
→ Utilisez **gpt-4o-mini** ou **gpt-3.5-turbo**

## Dépannage

### "Invalid API key"
Vérifiez que votre clé commence par `syn_` et est valide.

### "Model not found"
Assurez-vous d'utiliser un des modèles listés ci-dessus.

### Erreurs de connexion
Vérifiez que l'URL de base est correcte : `https://api.synthetic.new/openai/v1`

## Obtenir une clé API

Si vous avez besoin d'une nouvelle clé :
👉 Visitez [synthetic.new](https://synthetic.new) ou contactez le support Synthetic

## Limites

- Dépend de la disponibilité de l'API Synthetic
- Coûts selon le plan Synthetic
- Rate limiting selon votre abonnement

## Ressources

- Site officiel : https://synthetic.new
- Documentation API : Compatible OpenAI
- Support : Contactez Synthetic

---

**Note** : Votre clé API est déjà configurée dans `.env`. Redémarrez l'application pour l'utiliser !
