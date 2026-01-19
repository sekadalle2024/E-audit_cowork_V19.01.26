/**
 * Shadcn MCP Server
 * Fournit des outils pour générer et manipuler des composants Shadcn/UI
 */

import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import {
    CallToolRequestSchema,
    ListToolsRequestSchema,
} from '@modelcontextprotocol/sdk/types.js';

// Templates de composants Shadcn
const SHADCN_COMPONENTS = {
    button: {
        name: 'shadcn_button',
        description: 'Génère un composant Button Shadcn/UI',
        inputSchema: {
            type: 'object',
            properties: {
                text: { type: 'string', description: 'Texte du bouton' },
                variant: {
                    type: 'string',
                    enum: ['default', 'destructive', 'outline', 'secondary', 'ghost', 'link'],
                    description: 'Variant du bouton'
                },
                size: {
                    type: 'string',
                    enum: ['default', 'sm', 'lg', 'icon'],
                    description: 'Taille du bouton'
                }
            },
            required: ['text']
        }
    },
    card: {
        name: 'shadcn_card',
        description: 'Génère un composant Card Shadcn/UI',
        inputSchema: {
            type: 'object',
            properties: {
                title: { type: 'string', description: 'Titre de la carte' },
                description: { type: 'string', description: 'Description de la carte' },
                content: { type: 'string', description: 'Contenu de la carte' },
                footer: { type: 'string', description: 'Footer de la carte' }
            },
            required: ['title']
        }
    },
    form: {
        name: 'shadcn_form',
        description: 'Génère un composant Form Shadcn/UI',
        inputSchema: {
            type: 'object',
            properties: {
                fields: {
                    type: 'array',
                    items: {
                        type: 'object',
                        properties: {
                            name: { type: 'string' },
                            label: { type: 'string' },
                            type: { type: 'string' },
                            placeholder: { type: 'string' }
                        }
                    },
                    description: 'Champs du formulaire'
                }
            },
            required: ['fields']
        }
    },
    table: {
        name: 'shadcn_table',
        description: 'Génère un composant Table Shadcn/UI',
        inputSchema: {
            type: 'object',
            properties: {
                headers: {
                    type: 'array',
                    items: { type: 'string' },
                    description: 'En-têtes de colonnes'
                },
                rows: {
                    type: 'array',
                    items: {
                        type: 'array',
                        items: { type: 'string' }
                    },
                    description: 'Lignes de données'
                }
            },
            required: ['headers', 'rows']
        }
    },
    dialog: {
        name: 'shadcn_dialog',
        description: 'Génère un composant Dialog Shadcn/UI',
        inputSchema: {
            type: 'object',
            properties: {
                title: { type: 'string', description: 'Titre du dialog' },
                description: { type: 'string', description: 'Description du dialog' },
                triggerText: { type: 'string', description: 'Texte du bouton trigger' }
            },
            required: ['title']
        }
    },
    alert: {
        name: 'shadcn_alert',
        description: 'Génère un composant Alert Shadcn/UI',
        inputSchema: {
            type: 'object',
            properties: {
                title: { type: 'string', description: 'Titre de l\'alerte' },
                description: { type: 'string', description: 'Description de l\'alerte' },
                variant: {
                    type: 'string',
                    enum: ['default', 'destructive'],
                    description: 'Variant de l\'alerte'
                }
            },
            required: ['title']
        }
    }
};

// Générateurs de code
function generateButton(args) {
    const { text = 'Click me', variant = 'default', size = 'default' } = args;
    return `import { Button } from "@/components/ui/button"

export function ButtonComponent() {
  return (
    <Button variant="${variant}" size="${size}">
      ${text}
    </Button>
  )
}`;
}

function generateCard(args) {
    const { title, description = '', content = '', footer = '' } = args;
    return `import {
  Card,
  CardContent,
  CardDescription,
  CardFooter,
  CardHeader,
  CardTitle,
} from "@/components/ui/card"

export function CardComponent() {
  return (
    <Card>
      <CardHeader>
        <CardTitle>${title}</CardTitle>
        ${description ? `<CardDescription>${description}</CardDescription>` : ''}
      </CardHeader>
      ${content ? `<CardContent>\n        <p>${content}</p>\n      </CardContent>` : ''}
      ${footer ? `<CardFooter>\n        <p>${footer}</p>\n      </CardFooter>` : ''}
    </Card>
  )
}`;
}

function generateForm(args) {
    const { fields = [] } = args;
    const fieldComponents = fields.map(f => `
      <div className="space-y-2">
        <Label htmlFor="${f.name}">${f.label}</Label>
        <Input 
          id="${f.name}" 
          type="${f.type || 'text'}" 
          placeholder="${f.placeholder || ''}" 
        />
      </div>`).join('\n');

    return `import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"

export function FormComponent() {
  return (
    <form className="space-y-4">
      ${fieldComponents}
      <Button type="submit">Submit</Button>
    </form>
  )
}`;
}

function generateTable(args) {
    const { headers = [], rows = [] } = args;
    return `import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from "@/components/ui/table"

export function TableComponent() {
  return (
    <Table>
      <TableHeader>
        <TableRow>
          ${headers.map(h => `<TableHead>${h}</TableHead>`).join('\n          ')}
        </TableRow>
      </TableHeader>
      <TableBody>
        ${rows.map(row => `
        <TableRow>
          ${row.map(cell => `<TableCell>${cell}</TableCell>`).join('\n          ')}
        </TableRow>`).join('')}
      </TableBody>
    </Table>
  )
}`;
}

function generateDialog(args) {
    const { title, description = '', triggerText = 'Open Dialog' } = args;
    return `import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from "@/components/ui/dialog"
import { Button } from "@/components/ui/button"

export function DialogComponent() {
  return (
    <Dialog>
      <DialogTrigger asChild>
        <Button variant="outline">${triggerText}</Button>
      </DialogTrigger>
      <DialogContent>
        <DialogHeader>
          <DialogTitle>${title}</DialogTitle>
          ${description ? `<DialogDescription>${description}</DialogDescription>` : ''}
        </DialogHeader>
      </DialogContent>
    </Dialog>
  )
}`;
}

function generateAlert(args) {
    const { title, description = '', variant = 'default' } = args;
    return `import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert"

export function AlertComponent() {
  return (
    <Alert variant="${variant}">
      <AlertTitle>${title}</AlertTitle>
      ${description ? `<AlertDescription>${description}</AlertDescription>` : ''}
    </Alert>
  )
}`;
}

// Serveur MCP
const server = new Server(
    {
        name: 'shadcn-mcp-server',
        version: '1.0.0',
    },
    {
        capabilities: {
            tools: {},
        },
    }
);

// Liste des outils
server.setRequestHandler(ListToolsRequestSchema, async () => {
    return {
        tools: Object.values(SHADCN_COMPONENTS)
    };
});

// Exécution des outils
server.setRequestHandler(CallToolRequestSchema, async (request) => {
    const { name, arguments: args } = request.params;

    try {
        let result;

        switch (name) {
            case 'shadcn_button':
                result = generateButton(args);
                break;
            case 'shadcn_card':
                result = generateCard(args);
                break;
            case 'shadcn_form':
                result = generateForm(args);
                break;
            case 'shadcn_table':
                result = generateTable(args);
                break;
            case 'shadcn_dialog':
                result = generateDialog(args);
                break;
            case 'shadcn_alert':
                result = generateAlert(args);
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

// Démarrer le serveur
async function main() {
    const transport = new StdioServerTransport();
    await server.connect(transport);
    console.error('Shadcn MCP Server running on stdio');
}

main().catch((error) => {
    console.error('Server error:', error);
    process.exit(1);
});
