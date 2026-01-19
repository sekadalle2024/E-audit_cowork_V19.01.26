/**
 * Configuration du Backend Python E-audit
 * 
 * Ce fichier configure la connexion entre le frontend Electron
 * et le backend Python avec les agents LangGraph
 */

const BACKEND_CONFIG = {
    // URLs du backend
    urls: {
        local: 'http://localhost:5000',
        network: 'http://192.168.1.100:5000', // Remplacez par votre IP
    },

    // URL active (changez selon votre besoin)
    get baseUrl() {
        return this.urls.local; // ou this.urls.network pour accès réseau
    },

    // Endpoints disponibles
    endpoints: {
        // LangGraph Multi-Agents
        langgraph: {
            analyze: '/langgraph/analyze',
        },

        // Bash Executor
        bash: {
            execute: '/bash/execute',
            test: '/bash/test',
        },

        // Pandas API
        pandas: {
            analyze: '/pandas/analyze',
            query: '/pandas/query',
        },

        // États Financiers SYSCOHADA
        etatsFinanciers: {
            generate: '/etats-financiers/generate',
        },

        // Échantillonnage Audit
        echantillonnage: {
            calculate: '/echantillonnage/calculate',
        },

        // Documentation
        docs: '/docs',
        redoc: '/redoc',
    },

    // Timeout par défaut (ms)
    timeout: 60000, // 60 secondes

    // Obtenir l'URL complète d'un endpoint
    getUrl(category, endpoint) {
        const path = this.endpoints[category]?.[endpoint];
        if (!path) {
            throw new Error(`Endpoint non trouvé: ${category}.${endpoint}`);
        }
        return `${this.baseUrl}${path}`;
    },
};

/**
 * API Client pour le backend Python
 */
class BackendAPI {
    constructor(config = BACKEND_CONFIG) {
        this.config = config;
    }

    /**
     * Analyse de données avec LangGraph Multi-Agents
     * @param {File} file - Fichier Excel/CSV à analyser
     * @param {string} question - Question pour l'analyse
     * @param {string} analysisType - Type d'analyse (full, pandas_only, charts_only, interpret_only)
     * @returns {Promise<Object>} Résultats de l'analyse
     */
    async analyzeWithLangGraph(file, question = null, analysisType = 'full') {
        const formData = new FormData();
        formData.append('file', file);

        if (question) {
            formData.append('question', question);
        }

        formData.append('analysis_type', analysisType);

        try {
            const response = await fetch(
                this.config.getUrl('langgraph', 'analyze'),
                {
                    method: 'POST',
                    body: formData,
                }
            );

            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.detail || `HTTP ${response.status}`);
            }

            return await response.json();
        } catch (error) {
            console.error('Erreur analyse LangGraph:', error);
            throw error;
        }
    }

    /**
     * Exécute une commande bash
     * @param {string} command - Commande à exécuter
     * @param {string} workingDir - Répertoire de travail (optionnel)
     * @param {number} timeout - Timeout en secondes
     * @returns {Promise<Object>} Résultat de la commande
     */
    async executeBashCommand(command, workingDir = null, timeout = 30) {
        try {
            const response = await fetch(
                this.config.getUrl('bash', 'execute'),
                {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        command,
                        working_dir: workingDir,
                        timeout,
                        shell: true,
                    }),
                }
            );

            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.detail || `HTTP ${response.status}`);
            }

            return await response.json();
        } catch (error) {
            console.error('Erreur commande bash:', error);
            throw error;
        }
    }

    /**
     * Test de connexion au backend
     * @returns {Promise<boolean>} true si le backend est accessible
     */
    async testConnection() {
        try {
            const response = await fetch(
                this.config.getUrl('bash', 'test'),
                {
                    method: 'GET',
                    signal: AbortSignal.timeout(5000), // 5 secondes
                }
            );

            return response.ok;
        } catch (error) {
            console.error('Backend non accessible:', error);
            return false;
        }
    }

    /**
     * Analyse Pandas simple
     * @param {File} file - Fichier à analyser
     * @returns {Promise<Object>} Résultats de l'analyse
     */
    async analyzePandas(file) {
        const formData = new FormData();
        formData.append('file', file);

        try {
            const response = await fetch(
                this.config.getUrl('pandas', 'analyze'),
                {
                    method: 'POST',
                    body: formData,
                }
            );

            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.detail || `HTTP ${response.status}`);
            }

            return await response.json();
        } catch (error) {
            console.error('Erreur analyse Pandas:', error);
            throw error;
        }
    }

    /**
     * Génère les états financiers SYSCOHADA
     * @param {File} file - Fichier balance
     * @param {Object} options - Options de génération
     * @returns {Promise<Object>} États financiers générés
     */
    async generateEtatsFinanciers(file, options = {}) {
        const formData = new FormData();
        formData.append('file', file);

        if (options.exercice) {
            formData.append('exercice', options.exercice);
        }

        try {
            const response = await fetch(
                this.config.getUrl('etatsFinanciers', 'generate'),
                {
                    method: 'POST',
                    body: formData,
                }
            );

            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.detail || `HTTP ${response.status}`);
            }

            return await response.json();
        } catch (error) {
            console.error('Erreur génération états financiers:', error);
            throw error;
        }
    }

    /**
     * Calcule la taille d'échantillon pour audit
     * @param {Object} params - Paramètres de calcul
     * @returns {Promise<Object>} Résultats du calcul
     */
    async calculateEchantillonnage(params) {
        try {
            const response = await fetch(
                this.config.getUrl('echantillonnage', 'calculate'),
                {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify(params),
                }
            );

            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.detail || `HTTP ${response.status}`);
            }

            return await response.json();
        } catch (error) {
            console.error('Erreur calcul échantillonnage:', error);
            throw error;
        }
    }
}

// Instance globale de l'API
const backendAPI = new BackendAPI();

// Export pour utilisation dans d'autres modules
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { BACKEND_CONFIG, BackendAPI, backendAPI };
}

// Export ES6
export { BACKEND_CONFIG, BackendAPI, backendAPI };
export default backendAPI;
