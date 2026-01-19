/**
 * Test des Serveurs MCP
 */

import { spawn } from 'child_process';
import { fileURLToPath } from 'url';
import { dirname, join } from 'path';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

console.log('========================================');
console.log('Test des Serveurs MCP');
console.log('========================================\n');

// Test d'un serveur MCP
async function testMCPServer(name, serverPath) {
    console.log(`Test ${name}...`);

    return new Promise((resolve) => {
        const server = spawn('node', [serverPath], {
            stdio: ['pipe', 'pipe', 'pipe']
        });

        let output = '';
        let errorOutput = '';

        server.stdout.on('data', (data) => {
            output += data.toString();
        });

        server.stderr.on('data', (data) => {
            errorOutput += data.toString();
            if (errorOutput.includes('running on stdio')) {
                console.log(`✅ ${name} démarré avec succès`);
                server.kill();
                resolve(true);
            }
        });

        server.on('error', (error) => {
            console.log(`❌ ${name} erreur: ${error.message}`);
            resolve(false);
        });

        // Timeout après 5 secondes
        setTimeout(() => {
            if (!server.killed) {
                console.log(`⚠️ ${name} timeout`);
                server.kill();
                resolve(false);
            }
        }, 5000);

        // Envoyer une requête de test
        setTimeout(() => {
            const testRequest = JSON.stringify({
                jsonrpc: '2.0',
                id: 1,
                method: 'tools/list',
                params: {}
            }) + '\n';

            server.stdin.write(testRequest);
        }, 1000);
    });
}

async function runTests() {
    const servers = [
        {
            name: 'Shadcn MCP Server',
            path: join(__dirname, 'server', 'mcp', 'shadcn-mcp-server.js')
        },
        {
            name: 'D3.js MCP Server',
            path: join(__dirname, 'server', 'mcp', 'd3-mcp-server.js')
        },
        {
            name: 'Context7 MCP Server',
            path: join(__dirname, 'server', 'mcp', 'context7-mcp-server.js')
        }
    ];

    console.log('Démarrage des tests...\n');

    let successCount = 0;
    for (const server of servers) {
        const success = await testMCPServer(server.name, server.path);
        if (success) successCount++;
        console.log('');
    }

    console.log('========================================');
    console.log(`Tests terminés: ${successCount}/${servers.length} réussis`);
    console.log('========================================\n');

    if (successCount === servers.length) {
        console.log('✅ Tous les serveurs MCP fonctionnent correctement!');
        console.log('\nProchaines étapes:');
        console.log('1. Démarrez l\'application: start-all.bat');
        console.log('2. Sélectionnez "Agent JS Viz"');
        console.log('3. Testez avec: "Crée un bouton Shadcn"');
    } else {
        console.log('⚠️ Certains serveurs ont des problèmes.');
        console.log('\nDépannage:');
        console.log('1. Vérifiez les dépendances: npm install');
        console.log('2. Vérifiez les dépendances MCP: cd server/mcp && npm install');
        console.log('3. Consultez MCP_SERVERS_GUIDE.md');
    }
}

runTests().catch(console.error);
