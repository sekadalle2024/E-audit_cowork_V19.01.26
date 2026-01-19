/**
 * n8n Node - Agent JS Viz
 * Génère des visualisations D3.js et des composants Shadcn/UI
 */

import { jsVizAgent } from '../agents/js-viz-agent.js';

export class AgentJSViz {
    description = {
        displayName: 'E-audit Agent JS Viz',
        name: 'agentJSViz',
        icon: 'file:agentjsviz.svg',
        group: ['transform'],
        version: 1,
        description: 'Génère des visualisations D3.js et composants Shadcn/UI',
        defaults: {
            name: 'Agent JS Viz',
        },
        inputs: ['main'],
        outputs: ['main'],
        credentials: [],
        properties: [
            {
                displayName: 'Request',
                name: 'request',
                type: 'string',
                typeOptions: {
                    rows: 4,
                },
                default: '',
                placeholder: 'Crée un graphique en barres',
                description: 'Requête à envoyer à l\'agent',
                required: true,
            },
            {
                displayName: 'Output Type',
                name: 'outputType',
                type: 'options',
                options: [
                    {
                        name: 'Full Response',
                        value: 'full',
                    },
                    {
                        name: 'D3 Chart Only',
                        value: 'd3',
                    },
                    {
                        name: 'Shadcn Component Only',
                        value: 'shadcn',
                    },
                    {
                        name: 'JS Output Only',
                        value: 'js',
                    },
                ],
                default: 'full',
                description: 'Type de sortie',
            },
        ],
    };

    async execute() {
        const items = this.getInputData();
        const returnData = [];

        for (let i = 0; i < items.length; i++) {
            try {
                const request = this.getNodeParameter('request', i);
                const outputType = this.getNodeParameter('outputType', i);

                // Appel à l'agent JS Viz
                const result = await jsVizAgent.processRequest(request);

                let output = {};

                switch (outputType) {
                    case 'd3':
                        output = {
                            d3Chart: result.d3Chart,
                        };
                        break;
                    case 'shadcn':
                        output = {
                            shadcnComponent: result.shadcnComponent,
                        };
                        break;
                    case 'js':
                        output = {
                            jsCode: result.jsCode,
                            jsOutput: result.jsOutput,
                        };
                        break;
                    default:
                        output = {
                            success: result.success,
                            response: result.response,
                            jsCode: result.jsCode,
                            jsOutput: result.jsOutput,
                            d3Chart: result.d3Chart,
                            shadcnComponent: result.shadcnComponent,
                            errors: result.errors,
                        };
                }

                returnData.push({
                    json: output,
                });
            } catch (error) {
                if (this.continueOnFail()) {
                    returnData.push({
                        json: {
                            success: false,
                            error: error.message,
                        },
                    });
                    continue;
                }
                throw error;
            }
        }

        return [returnData];
    }
}
