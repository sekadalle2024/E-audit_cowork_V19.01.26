/**
 * JS Viz Provider
 * Provider pour l'agent JS Viz avec D3.js et Shadcn/UI
 */

import { BaseProvider } from './base-provider.js';
import { jsVizAgent } from '../agents/js-viz-agent.js';

export class JSVizProvider extends BaseProvider {
    constructor(config = {}) {
        super(config);
    }

    get name() {
        return 'jsviz';
    }

    async *query(options) {
        const { prompt } = options;

        try {
            console.log(`[JSViz] Requête: ${prompt.substring(0, 100)}...`);

            yield { type: 'status', message: '🎨 Agent JS Viz analyse votre requête...' };

            const result = await jsVizAgent.processRequest(prompt);

            if (!result.success) {
                yield { type: 'error', message: `❌ Erreur: ${result.error}` };
                return;
            }

            // Envoyer les messages de statut
            if (result.jsCode) {
                yield { type: 'status', message: '⚡ Exécution JavaScript...' };
            }

            if (result.d3Chart) {
                yield { type: 'status', message: '📊 Génération graphique D3.js...' };
            }

            if (result.shadcnComponent) {
                yield { type: 'status', message: '🎨 Génération composant Shadcn/UI...' };
            }

            // Envoyer la réponse
            yield { type: 'content', content: result.response };
            yield { type: 'done' };

        } catch (error) {
            console.error('[JSViz] Erreur:', error.message);
            yield { type: 'error', message: `❌ Erreur: ${error.message}` };
        }
    }
}
