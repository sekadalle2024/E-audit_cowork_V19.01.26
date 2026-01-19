# Configuration Google AI Studio

## Vue d'ensemble

Le provider Google AI utilise un système de **rotation automatique des clés API** pour contourner les limites de rate limiting de Google AI Studio.

## Configuration des clés API

### Méthode 1 : Variables d'environnement (Recommandé)

Ajoutez vos clés API dans le fichier `.env` :

```env
# Google AI Studio API Keys (rotation automatique)
GOOGLE_API_KEY_1=votre-premiere-cle
GOOGLE_API_KEY_2=votre-deuxieme-cle
GOOGLE_API_KEY_3=votre-troisieme-cle
# ... ajoutez autant de clés que nécessaire
```

Le système chargera automatiquement toutes les clés numérotées séquentiellement (`GOOGLE_API_KEY_1`, `GOOGLE_API_KEY_2`, etc.).

### Méthode 2 : Clé unique

Si vous n'avez qu'une seule clé :

```env
GOOGLE_API_KEY=votre-cle-unique
```

## Obtenir des clés API Google AI Studio

1. Visitez [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Connectez-vous avec votre compte Google
3. Cliquez sur "Get API Key" ou "Create API Key"
4. Copiez la clé générée
5. Répétez pour créer plusieurs clés (recommandé pour éviter les limites)

## Modèles disponibles

- **gemini-2.0-flash-exp** : Modèle expérimental le plus récent (par défaut)
- **gemini-1.5-flash** : Rapide et efficace
- **gemini-1.5-pro** : Le plus performant de la famille Gemini

## Fonctionnement de la rotation

1. À chaque requête, le système utilise la clé suivante dans la liste
2. Si une clé atteint sa limite (erreur 429), le système passe automatiquement à la suivante
3. Les clés tournent en boucle pour maximiser le débit
4. Les sessions de chat sont maintenues entre les requêtes

## Limites de rate

Google AI Studio offre :
- **Gratuit** : 15 requêtes par minute par clé
- **Avec facturation** : Limites plus élevées

Avec 8 clés, vous pouvez théoriquement faire **120 requêtes par minute** (15 × 8).

## Dépannage

### "No API keys configured"

Vérifiez que vos clés sont bien définies dans `.env` et que le serveur a été redémarré.

### Erreurs 429 (Rate Limit)

- Ajoutez plus de clés API dans `.env`
- Attendez quelques secondes entre les requêtes
- Vérifiez vos quotas sur Google AI Studio

### Erreurs d'authentification

- Vérifiez que vos clés API sont valides
- Assurez-vous qu'elles commencent par `AIza`
- Régénérez les clés si nécessaire sur Google AI Studio

## Exemple d'utilisation

1. Sélectionnez "Google AI" dans le menu déroulant des providers
2. Choisissez un modèle Gemini
3. Commencez à chatter !

Le système gérera automatiquement la rotation des clés en arrière-plan.
