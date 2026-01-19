/**
 * Context7 MCP Server
 * Fournit des outils pour rechercher de la documentation et du contexte
 */

import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import {
    CallToolRequestSchema,
    ListToolsRequestSchema,
} from '@modelcontextprotocol/sdk/types.js';
import https from 'https';

// Outils Context7
const CONTEXT7_TOOLS = {
    search_docs: {
        name: 'context7_search_docs',
        description: 'Recherche dans la documentation (React, D3.js, Shadcn, etc.)',
        inputSchema: {
            type: 'object',
            properties: {
                query: {
                    type: 'string',
                    description: 'Requête de recherche'
                },
                library: {
                    type: 'string',
                    enum: ['react', 'd3', 'shadcn', 'typescript', 'javascript', 'css'],
                    description: 'Librairie à rechercher'
                }
            },
            required: ['query']
        }
    },
    get_component_example: {
        name: 'context7_get_component_example',
        description: 'Obtient un exemple de composant',
        inputSchema: {
            type: 'object',
            properties: {
                component: {
                    type: 'string',
                    description: 'Nom du composant'
                },
                library: {
                    type: 'string',
                    enum: ['react', 'shadcn'],
                    description: 'Librairie du composant'
                }
            },
            required: ['component']
        }
    },
    get_api_reference: {
        name: 'context7_get_api_reference',
        description: 'Obtient la référence API d\'une fonction ou méthode',
        inputSchema: {
            type: 'object',
            properties: {
                api: {
                    type: 'string',
                    description: 'Nom de l\'API'
                },
                library: {
                    type: 'string',
                    description: 'Librairie'
                }
            },
            required: ['api']
        }
    }
};

// Base de connaissances locale
const KNOWLEDGE_BASE = {
    react: {
        useState: {
            description: 'Hook React pour gérer l\'état local',
            example: `import { useState } from 'react';

function Counter() {
  const [count, setCount] = useState(0);
  
  return (
    <div>
      <p>Count: {count}</p>
      <button onClick={() => setCount(count + 1)}>
        Increment
      </button>
    </div>
  );
}`,
            docs: 'https://react.dev/reference/react/useState'
        },
        useEffect: {
            description: 'Hook React pour les effets de bord',
            example: `import { useEffect, useState } from 'react';

function DataFetcher() {
  const [data, setData] = useState(null);
  
  useEffect(() => {
    fetch('/api/data')
      .then(res => res.json())
      .then(setData);
  }, []); // Empty deps = run once
  
  return <div>{data ? JSON.stringify(data) : 'Loading...'}</div>;
}`,
            docs: 'https://react.dev/reference/react/useEffect'
        }
    },
    d3: {
        select: {
            description: 'Sélectionne un élément DOM',
            example: `const svg = d3.select("#chart")
  .append("svg")
  .attr("width", 800)
  .attr("height", 400);`,
            docs: 'https://d3js.org/d3-selection/selecting'
        },
        scaleLinear: {
            description: 'Crée une échelle linéaire',
            example: `const xScale = d3.scaleLinear()
  .domain([0, 100])
  .range([0, 800]);

console.log(xScale(50)); // 400`,
            docs: 'https://d3js.org/d3-scale/linear'
        },
        line: {
            description: 'Générateur de ligne',
            example: `const line = d3.line()
  .x(d => xScale(d.x))
  .y(d => yScale(d.y));

svg.append("path")
  .datum(data)
  .attr("d", line)
  .attr("stroke", "steelblue");`,
            docs: 'https://d3js.org/d3-shape/line'
        }
    },
    shadcn: {
        button: {
            description: 'Composant Button Shadcn/UI',
            example: `import { Button } from "@/components/ui/button"

<Button variant="default">Click me</Button>
<Button variant="destructive">Delete</Button>
<Button variant="outline">Outline</Button>
<Button variant="ghost">Ghost</Button>`,
            docs: 'https://ui.shadcn.com/docs/components/button'
        },
        card: {
            description: 'Composant Card Shadcn/UI',
            example: `import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card"

<Card>
  <CardHeader>
    <CardTitle>Card Title</CardTitle>
    <CardDescription>Card Description</CardDescription>
  </CardHeader>
  <CardContent>
    <p>Card Content</p>
  </CardContent>
</Card>`,
            docs: 'https://ui.shadcn.com/docs/components/card'
        },
        form: {
            description: 'Composant Form Shadcn/UI avec validation',
            example: `import { useForm } from "react-hook-form"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"

function MyForm() {
  const { register, handleSubmit } = useForm();
  
  const onSubmit = (data) => {
    console.log(data);
  };
  
  return (
    <form onSubmit={handleSubmit(onSubmit)}>
      <div>
        <Label htmlFor="email">Email</Label>
        <Input {...register("email")} type="email" />
      </div>
      <Button type="submit">Submit</Button>
    </form>
  );
}`,
            docs: 'https://ui.shadcn.com/docs/components/form'
        }
    }
};

// Fonctions de recherche
function searchDocs(args) {
    const { query, library = 'react' } = args;
    const lib = KNOWLEDGE_BASE[library] || {};

    // Recherche simple par correspondance de mots-clés
    const results = [];
    const queryLower = query.toLowerCase();

    for (const [key, value] of Object.entries(lib)) {
        if (key.toLowerCase().includes(queryLower) ||
            value.description.toLowerCase().includes(queryLower)) {
            results.push({
                name: key,
                ...value
            });
        }
    }

    if (results.length === 0) {
        return `Aucun résultat trouvé pour "${query}" dans ${library}.\n\nSuggestions:\n- Vérifiez l'orthographe\n- Essayez des termes plus généraux\n- Consultez la documentation officielle`;
    }

    return results.map(r => `
**${r.name}**
${r.description}

Exemple:
\`\`\`${library === 'd3' ? 'javascript' : 'jsx'}
${r.example}
\`\`\`

Documentation: ${r.docs}
`).join('\n---\n');
}

function getComponentExample(args) {
    const { component, library = 'shadcn' } = args;
    const lib = KNOWLEDGE_BASE[library] || {};
    const comp = lib[component.toLowerCase()];

    if (!comp) {
        return `Composant "${component}" non trouvé dans ${library}.\n\nComposants disponibles:\n${Object.keys(lib).join(', ')}`;
    }

    return `
**${component}**
${comp.description}

Exemple:
\`\`\`jsx
${comp.example}
\`\`\`

Documentation: ${comp.docs}
`;
}

function getApiReference(args) {
    const { api, library = 'react' } = args;
    const lib = KNOWLEDGE_BASE[library] || {};
    const apiRef = lib[api.toLowerCase()];

    if (!apiRef) {
        return `API "${api}" non trouvée dans ${library}.\n\nAPIs disponibles:\n${Object.keys(lib).join(', ')}`;
    }

    return `
**${api}**
${apiRef.description}

Exemple:
\`\`\`${library === 'd3' ? 'javascript' : 'jsx'}
${apiRef.example}
\`\`\`

Documentation: ${apiRef.docs}
`;
}

// Serveur MCP
const server = new Server(
    {
        name: 'context7-mcp-server',
        version: '1.0.0',
    },
    {
        capabilities: {
            tools: {},
        },
    }
);

server.setRequestHandler(ListToolsRequestSchema, async () => {
    return {
        tools: Object.values(CONTEXT7_TOOLS)
    };
});

server.setRequestHandler(CallToolRequestSchema, async (request) => {
    const { name, arguments: args } = request.params;

    try {
        let result;

        switch (name) {
            case 'context7_search_docs':
                result = searchDocs(args);
                break;
            case 'context7_get_component_example':
                result = getComponentExample(args);
                break;
            case 'context7_get_api_reference':
                result = getApiReference(args);
                break;
            default:
                throw new Error(`Unknown tool: ${name}`);
        }

        return {
            content: [
                {
                    type: 'text',
                    text: result
                }
            ]
        };
    } catch (error) {
        return {
            content: [
                {
                    type: 'text',
                    text: `Error: ${error.message}`
                }
            ],
            isError: true
        };
    }
});

async function main() {
    const transport = new StdioServerTransport();
    await server.connect(transport);
    console.error('Context7 MCP Server running on stdio');
}

main().catch((error) => {
    console.error('Server error:', error);
    process.exit(1);
});
