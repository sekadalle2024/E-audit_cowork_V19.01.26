/**
 * Test de l'Agent JS Viz
 */

import { jsVizAgent } from './server/agents/js-viz-agent.js';

console.log('========================================');
console.log('Test Agent JS Viz');
console.log('========================================\n');

async function test() {
    try {
        // Test 1: Exécution JavaScript simple
        console.log('Test 1: Exécution JavaScript...');
        const result1 = await jsVizAgent.processRequest('Calcule la somme de 1 à 10');
        console.log('Résultat:', result1.success ? '✅' : '❌');
        if (result1.jsOutput) {
            console.log('Output:', result1.jsOutput);
        }
        console.log('');

        // Test 2: Génération graphique D3.js
        console.log('Test 2: Génération graphique D3.js...');
        const result2 = await jsVizAgent.processRequest('Crée un graphique en barres');
        console.log('Résultat:', result2.success ? '✅' : '❌');
        if (result2.d3Chart) {
            console.log('Graphique généré: output/d3-chart.html');
        }
        console.log('');

        // Test 3: Génération composant Shadcn
        console.log('Test 3: Génération composant Shadcn...');
        const result3 = await jsVizAgent.processRequest('Crée un bouton avec Shadcn');
        console.log('Résultat:', result3.success ? '✅' : '❌');
        if (result3.shadcnComponent) {
            console.log('Composant généré: output/shadcn-component.tsx');
        }
        console.log('');

        console.log('========================================');
        console.log('Tests terminés!');
        console.log('========================================');

    } catch (error) {
        console.error('Erreur:', error.message);
        console.error(error.stack);
    }
}

test();
