import { GoogleGenerativeAI } from '@google/generative-ai';
import { BaseProvider } from './base-provider.js';

/**
 * Google AI Studio provider with API key rotation
 */
export class GoogleProvider extends BaseProvider {
    constructor(config = {}) {
        super(config);

        // Charger les clés API depuis les variables d'environnement ou config
        this.apiKeys = config.apiKeys || this.loadApiKeysFromEnv();

        if (this.apiKeys.length === 0) {
            console.warn('[Google] No API keys configured. Please set GOOGLE_API_KEY_1, GOOGLE_API_KEY_2, etc. in .env');
        }

        this.currentKeyIndex = 0;
        this.defaultModel = config.model || 'gemini-1.5-flash';

        // Modèles disponibles (noms d'API officiels Google)
        this.availableModels = [
            'gemini-1.5-flash',
            'gemini-1.5-flash-8b',
            'gemini-1.5-pro',
            'gemini-exp-1206'
        ];

        console.log(`[Google] Initialized with ${this.apiKeys.length} API keys`);
    }

    get name() {
        return 'google';
    }

    /**
     * Charger les clés API depuis les variables d'environnement
     */
    loadApiKeysFromEnv() {
        const keys = [];
        let i = 1;

        while (process.env[`GOOGLE_API_KEY_${i}`]) {
            keys.push(process.env[`GOOGLE_API_KEY_${i}`]);
            i++;
        }

        // Fallback sur une clé unique si définie
        if (keys.length === 0 && process.env.GOOGLE_API_KEY) {
            keys.push(process.env.GOOGLE_API_KEY);
        }

        return keys;
    }

    /**
     * Obtenir la prochaine clé API (rotation)
     */
    getNextApiKey() {
        const key = this.apiKeys[this.currentKeyIndex];
        this.currentKeyIndex = (this.currentKeyIndex + 1) % this.apiKeys.length;
        console.log(`[Google] Using API key index: ${this.currentKeyIndex}/${this.apiKeys.length}`);
        return key;
    }

    /**
     * Créer un client Google AI avec rotation de clé
     */
    createClient() {
        const apiKey = this.getNextApiKey();
        return new GoogleGenerativeAI(apiKey);
    }

    /**
     * Execute a query using Google Gemini
     */
    async *query(params) {
        const {
            prompt,
            chatId,
            model = this.defaultModel,
            maxTurns = 20
        } = params;

        console.log('[Google] Starting query with model:', model);
        console.log('[Google] Chat ID:', chatId);

        try {
            // Créer un nouveau client avec rotation de clé
            const genAI = this.createClient();
            const geminiModel = genAI.getGenerativeModel({ model });

            // Récupérer l'historique de la session si elle existe
            let chat;
            const existingSession = this.getSession(chatId);

            if (existingSession) {
                console.log('[Google] Resuming chat session');
                chat = existingSession;
            } else {
                console.log('[Google] Creating new chat session');
                chat = geminiModel.startChat({
                    history: [],
                    generationConfig: {
                        maxOutputTokens: 8192,
                        temperature: 1.0,
                    },
                });

                if (chatId) {
                    this.setSession(chatId, chat);
                    yield {
                        type: 'session_init',
                        session_id: chatId,
                        provider: this.name
                    };
                }
            }

            // Envoyer le message et streamer la réponse
            console.log('[Google] Sending message...');
            const result = await chat.sendMessageStream(prompt);

            // Streamer les chunks de texte
            for await (const chunk of result.stream) {
                const chunkText = chunk.text();
                if (chunkText) {
                    yield {
                        type: 'text',
                        content: chunkText,
                        provider: this.name
                    };
                }
            }

            // Signal de fin
            yield {
                type: 'done',
                provider: this.name
            };

            console.log('[Google] Stream completed');

        } catch (error) {
            console.error('[Google] Error:', error);

            // Si erreur de rate limit, essayer avec une autre clé
            if (error.message?.includes('429') || error.message?.includes('quota')) {
                console.log('[Google] Rate limit hit, rotating to next key...');
                yield {
                    type: 'error',
                    message: 'Rate limit atteint, rotation vers une autre clé...',
                    provider: this.name
                };

                // Réessayer avec la clé suivante
                yield* this.query(params);
            } else {
                yield {
                    type: 'error',
                    message: error.message || 'Erreur Google AI',
                    provider: this.name
                };
            }
        }
    }

    /**
     * Cleanup resources
     */
    async cleanup() {
        console.log('[Google] Cleaning up sessions');
        this.sessions.clear();
        this.currentKeyIndex = 0;
    }
}
