/**
 * Agent Cowork Provider
 * Provider pour l'agent Cowork avec Python REPL et Bash
 * Backend Python avec agents LangGraph
 */

import axios from 'axios';
import { BaseProvider } from './base-provider.js';

const BACKEND_URL = process.env.COWORK_BACKEND_URL || 'http://localhost:5000';

export class CoworkProvider extends BaseProvider {
    constructor(config = {}) {
        super(config);
        this.baseUrl = config.baseUrl || BACKEND_URL;
        this.timeout = config.timeout || 120000;
    }

    get name() {
        return 'cowork';
    }

    async *query(options) {
        const { prompt } = options;

        try {
            console.log(`[Cowork] Requête: ${prompt.substring(0, 100)}...`);

            yield { type: 'status', message: '🤖 Agent Cowork analyse votre requête...' };

            console.log(`[Cowork] Appel API: ${this.baseUrl}/agent-cowork/process`);

            const response = await axios.post(
                `${this.baseUrl}/agent-cowork/process`,
                { request: prompt, context: options.context || null },
                { timeout: this.timeout, headers: { 'Content-Type': 'application/json' } }
            );

            console.log(`[Cowork] Réponse reçue:`, response.status);
            const result = response.data;
            console.log(`[Cowork] Success:`, result.success);
            console.log(`[Cowork] Messages:`, result.messages?.length || 0);
            console.log(`[Cowork] Python code:`, result.python_code ? 'oui' : 'non');
            console.log(`[Cowork] Final response:`, result.final_response ? 'oui' : 'non');

            if (result.messages && result.messages.length > 0) {
                for (const msg of result.messages) {
                    console.log(`[Cowork] Yield status:`, msg);
                    yield { type: 'status', message: msg };
                }
            }

            let formattedResponse = '';

            if (result.python_code) {
                formattedResponse += '**Code Python exécuté:**\n```python\n' + result.python_code + '\n```\n\n';
            }

            if (result.python_output) {
                formattedResponse += '**Résultat Python:**\n```\n' + result.python_output + '\n```\n\n';
            }

            if (result.bash_commands && result.bash_commands.length > 0) {
                formattedResponse += '**Commandes Bash exécutées:**\n';
                result.bash_commands.forEach((cmd, idx) => {
                    formattedResponse += `\`${cmd}\`\n`;
                    if (result.bash_outputs && result.bash_outputs[idx]) {
                        formattedResponse += '```\n' + result.bash_outputs[idx] + '\n```\n';
                    }
                });
                formattedResponse += '\n';
            }

            if (result.final_response) {
                formattedResponse += '**Réponse:**\n' + result.final_response;
            }

            if (result.errors && result.errors.length > 0) {
                formattedResponse += '\n\n**Erreurs:**\n';
                result.errors.forEach(err => formattedResponse += `- ❌ ${err}\n`);
            }

            console.log(`[Cowork] Formatted response length:`, formattedResponse.length);
            console.log(`[Cowork] Yield content...`);
            yield { type: 'content', content: formattedResponse || 'Agent Cowork a traité votre requête.' };
            console.log(`[Cowork] Yield done...`);
            yield { type: 'done' };
            console.log(`[Cowork] Query completed`);

        } catch (error) {
            console.error('[Cowork] Erreur:', error.message);
            console.error('[Cowork] Stack:', error.stack);

            if (error.code === 'ECONNREFUSED') {
                yield {
                    type: 'error',
                    message: `❌ Backend Python non accessible. Démarrez-le avec: cd py_backend && start-backend.bat`
                };
            } else {
                yield { type: 'error', message: `❌ Erreur: ${error.message}` };
            }
        }
    }
}
