import { BaseProvider } from './base-provider.js';

/**
 * Synthetic AI provider (OpenAI-compatible API)
 */
export class SyntheticProvider extends BaseProvider {
    constructor(config = {}) {
        super(config);

        this.apiKey = config.apiKey || process.env.SYNTHETIC_API_KEY || 'syn_02f6c98cf1e6267ffadb3da50ee16534';
        this.baseUrl = config.baseUrl || process.env.SYNTHETIC_BASE_URL || 'https://api.synthetic.new/openai/v1';
        this.defaultModel = config.model || 'gpt-4o';

        // Modèles disponibles (d'après la documentation Synthetic)
        this.availableModels = [
            // OpenAI
            'gpt-4o',
            'gpt-4o-mini',
            'gpt-4-turbo',
            'gpt-3.5-turbo',
            // Claude
            'claude-3-5-sonnet-20241022',
            'claude-3-5-haiku-20241022',
            // DeepSeek
            'hf:deepseek-ai/DeepSeek-R1-0528',
            'hf:deepseek-ai/DeepSeek-V3-0324',
            'hf:deepseek-ai/DeepSeek-V3.1',
            'hf:deepseek-ai/DeepSeek-V3.1-Terminus',
            'hf:deepseek-ai/DeepSeek-V3-2',
            // Llama
            'hf:meta-llama/Llama-3.3-70B-instruct',
            'hf:meta-llama/Llama-4-Maverick-17B-128E-instruct-FP8',
            // MiniMax
            'hf:MiniMaxAI/MiniMax-01/MiniMax-M21',
            'hf:MiniMaxAI/MiniMax-M2',
            // Kimi
            'hf:moonshot-ai/Kimi-k2-Thinking',
            // GLM
            'hf:zai-org/GLM-4.7'
        ];

        console.log(`[Synthetic] Initialized with base URL: ${this.baseUrl}`);
    }

    get name() {
        return 'synthetic';
    }

    /**
     * Execute a query using Synthetic API (OpenAI-compatible)
     */
    async *query(params) {
        const {
            prompt,
            chatId,
            model = this.defaultModel
        } = params;

        console.log('[Synthetic] Starting query with model:', model);
        console.log('[Synthetic] Chat ID:', chatId);

        try {
            // Récupérer l'historique de la session si elle existe
            let messages = [];
            const existingSession = this.getSession(chatId);

            if (existingSession) {
                console.log('[Synthetic] Resuming chat session');
                messages = existingSession;
            } else {
                console.log('[Synthetic] Creating new chat session');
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

            // Appel à l'API Synthetic (compatible OpenAI)
            const response = await fetch(`${this.baseUrl}/chat/completions`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${this.apiKey}`
                },
                body: JSON.stringify({
                    model: model,
                    messages: messages,
                    stream: true,
                    temperature: 0.7,
                    max_tokens: 4096
                })
            });

            if (!response.ok) {
                throw new Error(`Synthetic API error: ${response.status} ${response.statusText}`);
            }

            // Lire le stream SSE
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
                    if (line.startsWith('data: ')) {
                        const data = line.slice(6).trim();

                        if (data === '[DONE]') {
                            continue;
                        }

                        try {
                            const parsed = JSON.parse(data);
                            const content = parsed.choices?.[0]?.delta?.content;

                            if (content) {
                                assistantMessage += content;
                                yield {
                                    type: 'text',
                                    content: content,
                                    provider: this.name
                                };
                            }
                        } catch (e) {
                            // Ignorer les erreurs de parsing JSON
                        }
                    }
                }
            }

            // Sauvegarder la réponse dans l'historique
            messages.push({
                role: 'assistant',
                content: assistantMessage
            });

            if (chatId) {
                this.setSession(chatId, messages);
            }

            // Signal de fin
            yield {
                type: 'done',
                provider: this.name
            };

            console.log('[Synthetic] Stream completed');

        } catch (error) {
            console.error('[Synthetic] Error:', error);
            yield {
                type: 'error',
                message: error.message || 'Erreur Synthetic AI',
                provider: this.name
            };
        }
    }

    /**
     * Cleanup resources
     */
    async cleanup() {
        console.log('[Synthetic] Cleaning up sessions');
        this.sessions.clear();
    }
}
