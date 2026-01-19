/**
 * n8n Node - Agent Cowork
 * Exécute du code Python ou des commandes Bash via l'Agent Cowork
 */

import axios from 'axios';

export class AgentCowork {
    description = {
        displayName: 'E-audit Agent Cowork',
        name: 'agentCowork',
        icon: 'file:agentcowork.svg',
        group: ['transform'],
        version: 1,
        description: 'Exécute du code Python ou Bash via Agent Cowork',
        defaults: {
            name: 'Agent Cowork',
        },
        inputs: ['main'],
        outputs: ['main'],
        credentials: [],
        properties: [
            {
                displayName: 'Backend URL',
                name: 'backendUrl',
                type: 'string',
                default: 'http://localhost:5000',
                description: 'URL du backend Python',
            },
            {
                displayName: 'Request',
                name: 'request',
                type: 'string',
                typeOptions: {
                    rows: 4,
                },
                default: '',
                placeholder: 'Calcule la somme de 1 à 100',
                description: 'Requête à envoyer à l\'agent',
                required: true,
            },
            {
                displayName: 'Context',
                name: 'context',
                type: 'json',
                default: '{}',
                description: 'Contexte additionnel (JSON)',
            },
            {
                displayName: 'Timeout',
                name: 'timeout',
                type: 'number',
                default: 120000,
                description: 'Timeout en millisecondes',
            },
        ],
    };

    async execute() {
        const items = this.getInputData();
        const returnData = [];

        for (let i = 0; i < items.length; i++) {
            try {
                const backendUrl = this.getNodeParameter('backendUrl', i);
                const request = this.getNodeParameter('request', i);
                const contextStr = this.getNodeParameter('context', i);
                const timeout = this.getNodeParameter('timeout', i);

                let context = {};
                try {
                    context = typeof contextStr === 'string' ? JSON.parse(contextStr) : contextStr;
                } catch (e) {
                    context = {};
                }

                // Appel à l'API Agent Cowork
                const response = await axios.post(
                    `${backendUrl}/agent-cowork/process`,
                    {
                        request,
                        context,
                    },
                    {
                        timeout,
                        headers: {
                            'Content-Type': 'application/json',
                        },
                    }
                );

                const result = response.data;

                returnData.push({
                    json: {
                        success: result.success,
                        request: request,
                        python_code: result.python_code,
                        python_output: result.python_output,
                        bash_commands: result.bash_commands,
                        bash_outputs: result.bash_outputs,
                        final_response: result.final_response,
                        errors: result.errors,
                        messages: result.messages,
                    },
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
