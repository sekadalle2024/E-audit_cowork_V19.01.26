# 🎤 Mode Vocal E-audit

## Vue d'ensemble

Le mode vocal permet d'interagir avec E-audit en utilisant votre voix au lieu du clavier.

## Fonctionnalités

### 1. Reconnaissance vocale (Speech-to-Text)
- ✅ Parlez dans votre microphone
- ✅ Le texte est automatiquement transcrit
- ✅ Inséré dans le champ de saisie
- ✅ Prêt à être envoyé

### 2. Synthèse vocale (Text-to-Speech)
- ✅ Les réponses peuvent être lues à voix haute
- ✅ Voix naturelle en français
- ✅ Contrôle du volume et de la vitesse

## Utilisation

### Activer le mode vocal

1. Cliquez sur le bouton **microphone** 🎤
2. Autorisez l'accès au microphone (première fois)
3. Parlez clairement
4. Le bouton devient rouge pendant l'enregistrement
5. Arrêtez automatiquement après la fin de votre phrase
6. Le texte apparaît dans le champ de saisie

### Envoyer le message

1. Vérifiez le texte transcrit
2. Modifiez si nécessaire
3. Cliquez sur le bouton d'envoi ou appuyez sur Entrée

## Modèle recommandé

Pour une expérience optimale avec le mode vocal, utilisez :

**Provider** : Google AI  
**Modèle** : **Gemini 2.5 Audio Dialog**

Ce modèle est spécialement optimisé pour les conversations vocales.

## Configuration

### Langue

Par défaut : **Français (fr-FR)**

Pour changer la langue dans `renderer/voice.js` :

```javascript
this.recognition.lang = 'fr-FR'; // Français
// ou
this.recognition.lang = 'en-US'; // Anglais
// ou
this.recognition.lang = 'es-ES'; // Espagnol
```

### Paramètres de reconnaissance

```javascript
this.recognition.continuous = false;  // Un message à la fois
this.recognition.interimResults = false;  // Résultats finaux uniquement
```

## Compatibilité

### Navigateurs supportés

✅ **Chrome** / **Edge** (Chromium) - Recommandé  
✅ **Safari** (macOS/iOS)  
⚠️ **Firefox** - Support limité  
❌ **Electron** - Nécessite configuration

### Systèmes d'exploitation

✅ **Windows** 10/11  
✅ **macOS** 10.15+  
✅ **Linux** (avec support audio)  
✅ **Android** / **iOS**

## Permissions

### Première utilisation

Le navigateur demandera l'autorisation d'accéder au microphone :

1. Cliquez sur **"Autoriser"**
2. L'icône du microphone apparaît dans la barre d'adresse
3. Le mode vocal est maintenant actif

### Révoquer les permissions

**Chrome/Edge** :
1. Cliquez sur l'icône du cadenas dans la barre d'adresse
2. Paramètres du site → Microphone → Bloquer

**Safari** :
1. Safari → Préférences → Sites web → Microphone

## Dépannage

### "Microphone non autorisé"

**Solution** :
1. Vérifiez les permissions du navigateur
2. Autorisez l'accès au microphone
3. Rechargez la page

### "Aucune parole détectée"

**Solution** :
1. Vérifiez que votre microphone fonctionne
2. Parlez plus fort et plus clairement
3. Réduisez le bruit ambiant
4. Vérifiez le microphone par défaut dans les paramètres système

### "Reconnaissance vocale non disponible"

**Solution** :
1. Utilisez Chrome ou Edge (meilleur support)
2. Vérifiez que vous êtes en HTTPS (ou localhost)
3. Mettez à jour votre navigateur

### Le bouton microphone est grisé

**Cause** : Reconnaissance vocale non supportée par le navigateur

**Solution** :
1. Utilisez Chrome, Edge ou Safari
2. Mettez à jour votre navigateur
3. Vérifiez que vous n'êtes pas en navigation privée

## API utilisée

### Web Speech API

Le mode vocal utilise l'API Web Speech standard :

- **SpeechRecognition** : Reconnaissance vocale (Speech-to-Text)
- **SpeechSynthesis** : Synthèse vocale (Text-to-Speech)

Documentation : https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API

## Fonctionnalités avancées

### Synthèse vocale des réponses

Pour activer la lecture automatique des réponses :

```javascript
// Dans renderer.js, après réception d'une réponse
if (window.voiceMode) {
    window.voiceMode.speak(responseText);
}
```

### Langues multiples

Langues supportées :
- Français : `fr-FR`
- Anglais (US) : `en-US`
- Anglais (UK) : `en-GB`
- Espagnol : `es-ES`
- Allemand : `de-DE`
- Italien : `it-IT`
- Portugais : `pt-BR`

### Commandes vocales

Vous pouvez ajouter des commandes vocales personnalisées :

```javascript
handleTranscript(transcript) {
    // Commandes spéciales
    if (transcript.toLowerCase().includes('nouveau chat')) {
        startNewChat();
        return;
    }
    
    if (transcript.toLowerCase().includes('effacer')) {
        clearInput();
        return;
    }
    
    // Sinon, insérer le texte normalement
    this.insertTranscript(transcript);
}
```

## Sécurité et confidentialité

### Traitement local

- ✅ La reconnaissance vocale est traitée **localement** par le navigateur
- ✅ Aucune donnée audio n'est envoyée à des serveurs tiers
- ✅ Seul le texte transcrit est envoyé à l'API d'IA

### Données audio

- ❌ L'audio n'est **pas enregistré**
- ❌ L'audio n'est **pas stocké**
- ✅ Traitement en temps réel uniquement

## Raccourcis clavier

| Raccourci | Action |
|-----------|--------|
| Clic sur 🎤 | Démarrer/Arrêter l'enregistrement |
| Entrée | Envoyer le message transcrit |
| Échap | Annuler l'enregistrement |

## Indicateurs visuels

### États du bouton microphone

| État | Apparence | Signification |
|------|-----------|---------------|
| Normal | Gris | Prêt à enregistrer |
| Enregistrement | Rouge pulsant | Enregistrement en cours |
| Désactivé | Gris clair | Non disponible |

## Performances

### Latence

- **Reconnaissance** : ~1-2 secondes après la fin de la parole
- **Transcription** : Instantanée
- **Synthèse** : Instantanée

### Précision

La précision dépend de :
- ✅ Qualité du microphone
- ✅ Clarté de la prononciation
- ✅ Niveau de bruit ambiant
- ✅ Langue sélectionnée

## Limitations

### Reconnaissance vocale

- ⚠️ Nécessite une connexion internet (pour certains navigateurs)
- ⚠️ Peut avoir des difficultés avec les accents forts
- ⚠️ Ponctuation automatique limitée
- ⚠️ Termes techniques peuvent être mal transcrits

### Synthèse vocale

- ⚠️ Voix synthétique (pas naturelle à 100%)
- ⚠️ Intonation limitée
- ⚠️ Peut avoir des difficultés avec certains mots

## Améliorations futures

### Prévues

- [ ] Lecture automatique des réponses
- [ ] Commandes vocales personnalisées
- [ ] Support de plus de langues
- [ ] Amélioration de la ponctuation
- [ ] Historique des transcriptions
- [ ] Mode conversation continue

### En développement

- [ ] Intégration native avec Gemini Audio Dialog
- [ ] Streaming audio bidirectionnel
- [ ] Réduction de bruit avancée
- [ ] Détection automatique de la langue

## Ressources

- **Web Speech API** : https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API
- **Gemini Audio Dialog** : https://ai.google.dev/gemini-api/docs/audio
- **Support navigateurs** : https://caniuse.com/speech-recognition

---

## Résumé

**Mode vocal activé** : ✅  
**Reconnaissance vocale** : ✅ Web Speech API  
**Synthèse vocale** : ✅ Disponible  
**Modèle recommandé** : Gemini 2.5 Audio Dialog  
**Langue** : Français (fr-FR)  

**Pour utiliser** :
1. Cliquez sur le bouton 🎤
2. Parlez clairement
3. Le texte apparaît automatiquement
4. Envoyez votre message

---

**Date** : 19 janvier 2026  
**Version** : 2.3.0 - Mode Vocal  
**Statut** : ✅ Fonctionnel
