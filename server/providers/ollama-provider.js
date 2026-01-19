import { BaseProvider } from './base-provider.js';

/**
 * Ollama provider for local models
 */
export class OllamaProvider extends BaseProvider {
    constructor(config = {}) {
        super(config);

        this.baseUrl = config.baseUrl || process.env.OLLAMA_BASE_URL || 'http://localhost:11434';
        this.defaultModel = config.model || process.env.OLLAMA_DEFAULT_MODEL || 'llama2';

        // Charger les modèles disponibles depuis la config ou l'env
        this.availableModels = config.models || this.loadModelsFromEnv();

        console.log(`[Ollama] Initialized with base URL: ${this.baseUrl}`);
        console.log(`[Ollama] Available models: ${this.availableModels.join(', ')}`);
    }

    get name() {
        return 'ollama';
    }

    /**
     * Charger les modèles depuis les variables d'environnement
     */
    loadModelsFromEnv() {
        const modelsEnv = process.env.OLLAMA_MODELS;
        if (modelsEnv) {
            return modelsEnv.split(',').map(m => m.trim());
        }

        // Modèles par défaut si non configurés
        return [
            'llama2',
            'llama3',
            'mistral',
            'codellama',
            'phi',
            'gemma'
        ];
    }

    /**
     * Execute a query using Ollama
     */
    async *query(params) {
        const {
            prompt,
            chatId,
            model = this.defaultModel
        } = params;

        console.log('[Ollama] Starting query with model:', model);
        console.log('[Ollama] Chat ID:', chatId);

        try {
            // Récupérer l'historique de la session si elle existe
            let messages = [];
            const existingSession = this.getSession(chatId);

            if (existingSession) {
                console.log('[Ollama] Resuming chat session');
                messages = existingSession;
            } else {
                console.log('[Ollama] Creating new chat session');
                if (chatId) {
                    yield {
                        type: 'session_init',
                        session_id: chatId,
                        provider: this.name
                    };
                }
            }

            // Ajouter le nouveau message utilisateur
            messages.push({
                role: 'user',
                content: prompt
            });

            // Appel à l'API Ollama avec streaming
            const response = await fetch(`${this.baseUrl}/api/chat`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    model: model,
                    messages: messages,
                    stream: true
                })
            });

            if (!response.ok) {
                throw new Error(`Ollama API error: ${response.status} ${response.statusText}`);
            }

            // Lire le stream ligne par ligne
            const reader = response.body.getReader();
            const decoder = new TextDecoder();
            let buffer = '';
            let assistantMessage = '';

            while (true) {
                const { done, value } = await reader.read();
                if (done) break;

                buffer += decoder.decode(value, { stream: true });
                const lines = buffer.split('\n');
                buffer = lines.pop() || '';

                for (const line of lines) {
                    if (line.trim()) {
                        try {
                            const data = JSON.parse(line);

                            if (data.message?.content) {
                                const content = data.message.content;
                                assistantMessage += content;

                                yield {
                                    type: 'text',
                                    content: content,
                                    provider: this.name
                                };
                            }

                            if (data.done) {
                                // Sauvegarder la réponse dans l'historique
                                messages.push({
                                    role: 'assistant',
                                    content: assistantMessage
                                });

                                if (chatId) {
                                    this.setSession(chatId, messages);
                                }
                            }
                        } catch (e) {
                            console.error('[Ollama] Error parsing JSON:', e);
                        }
                    }
                }
            }

            // Signal de fin
            yield {
                type: 'done',
                provider: this.name
            };

            console.log('[Ollama] Stream completed');

        } catch (error) {
            console.error('[Ollama] Error:', error);
            yield {
                type: 'error',
                message: error.message || 'Erreur Ollama',
                provider: this.name
            };
        }
    }

    /**
     * Récupérer la liste des modèles disponibles depuis Ollama
     */
    async fetchAvailableModels() {
        try {
            const response = await fetch(`${this.baseUrl}/api/tags`);
            if (response.ok) {
                const data = await response.json();
                return data.models?.map(m => m.name) || [];
            }
        } catch (error) {
            console.error('[Ollama] Error fetching models:', error);
        }
        return this.availableModels;
    }

    /**
     * Cleanup resources
     */
    async cleanup() {
        console.log('[Ollama] Cleaning up sessions');
        this.sessions.clear();
    }
}
