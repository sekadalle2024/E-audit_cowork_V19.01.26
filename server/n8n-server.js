/**
 * n8n Server for E-audit
 * Démarre n8n localement et configure les nodes personnalisés
 */

import { spawn } from 'child_process';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

// Configuration n8n
const N8N_PORT = process.env.N8N_PORT || 5678;
const N8N_HOST = process.env.N8N_HOST || 'localhost';

console.log('========================================');
console.log('n8n Agent Builder - E-audit');
console.log('========================================\n');

console.log('Configuration:');
console.log(`  Port: ${N8N_PORT}`);
console.log(`  Host: ${N8N_HOST}`);
console.log(`  URL: http://${N8N_HOST}:${N8N_PORT}`);
console.log('');

// Démarrer n8n
console.log('Démarrage de n8n...\n');

const n8nProcess = spawn('npx', ['n8n', 'start'], {
    env: {
        ...process.env,
        N8N_PORT: N8N_PORT,
        N8N_HOST: N8N_HOST,
        N8N_BASIC_AUTH_ACTIVE: 'false',
        N8N_CUSTOM_EXTENSIONS: path.join(__dirname, 'n8n-nodes'),
        N8N_EDITOR_BASE_URL: `http://${N8N_HOST}:${N8N_PORT}`,
        N8N_PROTOCOL: 'http',
        N8N_DISABLE_PRODUCTION_MAIN_PROCESS: 'true'
    },
    stdio: 'inherit',
    shell: true
});

n8nProcess.on('error', (error) => {
    console.error('Erreur n8n:', error);
    process.exit(1);
});

n8nProcess.on('exit', (code) => {
    console.log(`\nn8n arrêté avec le code ${code}`);
    process.exit(code);
});

// Gestion de l'arrêt propre
process.on('SIGINT', () => {
    console.log('\nArrêt de n8n...');
    n8nProcess.kill('SIGINT');
});

process.on('SIGTERM', () => {
    console.log('\nArrêt de n8n...');
    n8nProcess.kill('SIGTERM');
});

console.log('========================================');
console.log('n8n démarré avec succès!');
console.log('========================================');
console.log('');
console.log('Accédez à l\'interface:');
console.log(`  http://${N8N_HOST}:${N8N_PORT}`);
console.log('');
console.log('Nodes personnalisés E-audit:');
console.log('  • Agent Cowork');
console.log('  • Agent JS Viz');
console.log('  • MCP Shadcn');
console.log('  • MCP D3.js');
console.log('  • Data Analysis');
console.log('  • Web Scraper');
console.log('');
console.log('Appuyez sur Ctrl+C pour arrêter');
console.log('========================================\n');
