/**
 * JS Viz Agent - LangGraph.js Agent
 * Capable de manipuler D3.js et Shadcn/UI avec JavaScript REPL
 */

import { StateGraph, END } from '@langchain/langgraph';
import { ChatOpenAI } from '@langchain/openai';
import vm from 'vm';
import fs from 'fs/promises';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

// Configuration API - Synthetic (DeepSeek V3.1)
const SYNTHETIC_API_KEY = process.env.SYNTHETIC_API_KEY || "syn_02f6c98cf1e6267ffadb3da50ee16534";
const SYNTHETIC_BASE_URL = "https://api.synthetic.new/openai/v1";
const DEEPSEEK_MODEL = "hf:deepseek-ai/DeepSeek-V3.1";

/**
 * JavaScript REPL sécurisé
 */
class SecureJavaScriptREPL {
    constructor() {
        this.context = this.createSandbox();
    }

    createSandbox() {
        const sandbox = {
            console: console,
            setTimeout: setTimeout,
            setInterval: setInterval,
            clearTimeout: clearTimeout,
            clearInterval: clearInterval,
            Buffer: Buffer,
            JSON: JSON,
            Math: Math,
            Date: Date,
            Array: Array,
            Object: Object,
            String: String,
            Number: Number,
            Boolean: Boolean,
            RegExp: RegExp,
            Error: Error,
            // Résultats stockés
            __results: {},
            __output: [],
            // Helper pour stocker des résultats
            save: (key, value) => {
                sandbox.__results[key] = value;
                return value;
            },
            // Helper pour logger
            log: (...args) => {
                const message = args.map(a =>
                    typeof a === 'object' ? JSON.stringify(a, null, 2) : String(a)
                ).join(' ');
                sandbox.__output.push(message);
                console.log(...args);
                return message;
            }
        };

        return vm.createContext(sandbox);
    }

    execute(code) {
        try {
            // Réinitialiser l'output
            this.context.__output = [];

            // Exécuter le code
            const result = vm.runInContext(code, this.context, {
                timeout: 30000, // 30 secondes max
                displayErrors: true
            });

            // Récupérer l'output
            const output = this.context.__output.join('\n');

            return {
                success: true,
                result: result,
                output: output,
                stored: this.context.__results
            };
        } catch (error) {
            return {
                success: false,
                error: error.message,
                stack: error.stack
            };
        }
    }

    reset() {
        this.context = this.createSandbox();
    }
}

/**
 * Générateur D3.js
 */
class D3Generator {
    static generateChart(type, data, options = {}) {
        const templates = {
            bar: this.barChart,
            line: this.lineChart,
            pie: this.pieChart,
            scatter: this.scatterChart,
            area: this.areaChart
        };

        const generator = templates[type] || templates.bar;
        return generator(data, options);
    }

    static barChart(data, options) {
        return `
<!DOCTYPE html>
<html>
<head>
    <script src="https://d3js.org/d3.v7.min.js"></script>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; }
        .bar { fill: steelblue; }
        .bar:hover { fill: orange; }
        .axis { font-size: 12px; }
    </style>
</head>
<body>
    <div id="chart"></div>
    <script>
        const data = ${JSON.stringify(data)};
        const margin = {top: 20, right: 20, bottom: 30, left: 40};
        const width = ${options.width || 800} - margin.left - margin.right;
        const height = ${options.height || 400} - margin.top - margin.bottom;

        const svg = d3.select("#chart")
            .append("svg")
            .attr("width", width + margin.left + margin.right)
            .attr("height", height + margin.top + margin.bottom)
            .append("g")
            .attr("transform", "translate(" + margin.left + "," + margin.top + ")");

        const x = d3.scaleBand()
            .range([0, width])
            .padding(0.1)
            .domain(data.map(d => d.label));

        const y = d3.scaleLinear()
            .range([height, 0])
            .domain([0, d3.max(data, d => d.value)]);

        svg.selectAll(".bar")
            .data(data)
            .enter().append("rect")
            .attr("class", "bar")
            .attr("x", d => x(d.label))
            .attr("width", x.bandwidth())
            .attr("y", d => y(d.value))
            .attr("height", d => height - y(d.value));

        svg.append("g")
            .attr("class", "axis")
            .attr("transform", "translate(0," + height + ")")
            .call(d3.axisBottom(x));

        svg.append("g")
            .attr("class", "axis")
            .call(d3.axisLeft(y));
    </script>
</body>
</html>`;
    }

    static lineChart(data, options) {
        return `
<!DOCTYPE html>
<html>
<head>
    <script src="https://d3js.org/d3.v7.min.js"></script>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; }
        .line { fill: none; stroke: steelblue; stroke-width: 2px; }
        .dot { fill: steelblue; }
        .axis { font-size: 12px; }
    </style>
</head>
<body>
    <div id="chart"></div>
    <script>
        const data = ${JSON.stringify(data)};
        const margin = {top: 20, right: 20, bottom: 30, left: 50};
        const width = ${options.width || 800} - margin.left - margin.right;
        const height = ${options.height || 400} - margin.top - margin.bottom;

        const svg = d3.select("#chart")
            .append("svg")
            .attr("width", width + margin.left + margin.right)
            .attr("height", height + margin.top + margin.bottom)
            .append("g")
            .attr("transform", "translate(" + margin.left + "," + margin.top + ")");

        const x = d3.scaleLinear()
            .range([0, width])
            .domain(d3.extent(data, (d, i) => i));

        const y = d3.scaleLinear()
            .range([height, 0])
            .domain([0, d3.max(data, d => d.value)]);

        const line = d3.line()
            .x((d, i) => x(i))
            .y(d => y(d.value));

        svg.append("path")
            .datum(data)
            .attr("class", "line")
            .attr("d", line);

        svg.selectAll(".dot")
            .data(data)
            .enter().append("circle")
            .attr("class", "dot")
            .attr("cx", (d, i) => x(i))
            .attr("cy", d => y(d.value))
            .attr("r", 4);

        svg.append("g")
            .attr("class", "axis")
            .attr("transform", "translate(0," + height + ")")
            .call(d3.axisBottom(x));

        svg.append("g")
            .attr("class", "axis")
            .call(d3.axisLeft(y));
    </script>
</body>
</html>`;
    }

    static pieChart(data, options) {
        return `
<!DOCTYPE html>
<html>
<head>
    <script src="https://d3js.org/d3.v7.min.js"></script>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; }
        .arc text { font-size: 12px; fill: white; }
    </style>
</head>
<body>
    <div id="chart"></div>
    <script>
        const data = ${JSON.stringify(data)};
        const width = ${options.width || 600};
        const height = ${options.height || 400};
        const radius = Math.min(width, height) / 2;

        const color = d3.scaleOrdinal(d3.schemeCategory10);

        const svg = d3.select("#chart")
            .append("svg")
            .attr("width", width)
            .attr("height", height)
            .append("g")
            .attr("transform", "translate(" + width / 2 + "," + height / 2 + ")");

        const pie = d3.pie()
            .value(d => d.value);

        const arc = d3.arc()
            .innerRadius(0)
            .outerRadius(radius);

        const arcs = svg.selectAll(".arc")
            .data(pie(data))
            .enter().append("g")
            .attr("class", "arc");

        arcs.append("path")
            .attr("d", arc)
            .attr("fill", (d, i) => color(i));

        arcs.append("text")
            .attr("transform", d => "translate(" + arc.centroid(d) + ")")
            .attr("text-anchor", "middle")
            .text(d => d.data.label);
    </script>
</body>
</html>`;
    }

    static scatterChart(data, options) {
        return `
<!DOCTYPE html>
<html>
<head>
    <script src="https://d3js.org/d3.v7.min.js"></script>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; }
        .dot { fill: steelblue; opacity: 0.7; }
        .dot:hover { fill: orange; opacity: 1; }
        .axis { font-size: 12px; }
    </style>
</head>
<body>
    <div id="chart"></div>
    <script>
        const data = ${JSON.stringify(data)};
        const margin = {top: 20, right: 20, bottom: 30, left: 40};
        const width = ${options.width || 800} - margin.left - margin.right;
        const height = ${options.height || 400} - margin.top - margin.bottom;

        const svg = d3.select("#chart")
            .append("svg")
            .attr("width", width + margin.left + margin.right)
            .attr("height", height + margin.top + margin.bottom)
            .append("g")
            .attr("transform", "translate(" + margin.left + "," + margin.top + ")");

        const x = d3.scaleLinear()
            .range([0, width])
            .domain(d3.extent(data, d => d.x));

        const y = d3.scaleLinear()
            .range([height, 0])
            .domain(d3.extent(data, d => d.y));

        svg.selectAll(".dot")
            .data(data)
            .enter().append("circle")
            .attr("class", "dot")
            .attr("cx", d => x(d.x))
            .attr("cy", d => y(d.y))
            .attr("r", 5);

        svg.append("g")
            .attr("class", "axis")
            .attr("transform", "translate(0," + height + ")")
            .call(d3.axisBottom(x));

        svg.append("g")
            .attr("class", "axis")
            .call(d3.axisLeft(y));
    </script>
</body>
</html>`;
    }

    static areaChart(data, options) {
        return `
<!DOCTYPE html>
<html>
<head>
    <script src="https://d3js.org/d3.v7.min.js"></script>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; }
        .area { fill: steelblue; opacity: 0.5; }
        .line { fill: none; stroke: steelblue; stroke-width: 2px; }
        .axis { font-size: 12px; }
    </style>
</head>
<body>
    <div id="chart"></div>
    <script>
        const data = ${JSON.stringify(data)};
        const margin = {top: 20, right: 20, bottom: 30, left: 50};
        const width = ${options.width || 800} - margin.left - margin.right;
        const height = ${options.height || 400} - margin.top - margin.bottom;

        const svg = d3.select("#chart")
            .append("svg")
            .attr("width", width + margin.left + margin.right)
            .attr("height", height + margin.top + margin.bottom)
            .append("g")
            .attr("transform", "translate(" + margin.left + "," + margin.top + ")");

        const x = d3.scaleLinear()
            .range([0, width])
            .domain(d3.extent(data, (d, i) => i));

        const y = d3.scaleLinear()
            .range([height, 0])
            .domain([0, d3.max(data, d => d.value)]);

        const area = d3.area()
            .x((d, i) => x(i))
            .y0(height)
            .y1(d => y(d.value));

        const line = d3.line()
            .x((d, i) => x(i))
            .y(d => y(d.value));

        svg.append("path")
            .datum(data)
            .attr("class", "area")
            .attr("d", area);

        svg.append("path")
            .datum(data)
            .attr("class", "line")
            .attr("d", line);

        svg.append("g")
            .attr("class", "axis")
            .attr("transform", "translate(0," + height + ")")
            .call(d3.axisBottom(x));

        svg.append("g")
            .attr("class", "axis")
            .call(d3.axisLeft(y));
    </script>
</body>
</html>`;
    }
}

/**
 * Générateur Shadcn/UI
 */
class ShadcnGenerator {
    static generateComponent(type, props = {}) {
        const templates = {
            button: this.button,
            card: this.card,
            dialog: this.dialog,
            form: this.form,
            table: this.table,
            alert: this.alert
        };

        const generator = templates[type] || templates.button;
        return generator(props);
    }

    static button(props) {
        const { text = 'Click me', variant = 'default', size = 'default' } = props;
        return `
import { Button } from "@/components/ui/button"

export function ButtonDemo() {
  return (
    <Button variant="${variant}" size="${size}">
      ${text}
    </Button>
  )
}`;
    }

    static card(props) {
        const { title = 'Card Title', description = 'Card description', content = 'Card content' } = props;
        return `
import {
  Card,
  CardContent,
  CardDescription,
  CardFooter,
  CardHeader,
  CardTitle,
} from "@/components/ui/card"

export function CardDemo() {
  return (
    <Card>
      <CardHeader>
        <CardTitle>${title}</CardTitle>
        <CardDescription>${description}</CardDescription>
      </CardHeader>
      <CardContent>
        <p>${content}</p>
      </CardContent>
    </Card>
  )
}`;
    }

    static dialog(props) {
        const { title = 'Dialog Title', description = 'Dialog description' } = props;
        return `
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from "@/components/ui/dialog"
import { Button } from "@/components/ui/button"

export function DialogDemo() {
  return (
    <Dialog>
      <DialogTrigger asChild>
        <Button variant="outline">Open Dialog</Button>
      </DialogTrigger>
      <DialogContent>
        <DialogHeader>
          <DialogTitle>${title}</DialogTitle>
          <DialogDescription>${description}</DialogDescription>
        </DialogHeader>
      </DialogContent>
    </Dialog>
  )
}`;
    }

    static form(props) {
        const { fields = [] } = props;
        const fieldComponents = fields.map(f => `
        <div className="space-y-2">
          <Label htmlFor="${f.name}">${f.label}</Label>
          <Input id="${f.name}" type="${f.type || 'text'}" placeholder="${f.placeholder || ''}" />
        </div>`).join('\n');

        return `
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"

export function FormDemo() {
  return (
    <form className="space-y-4">
      ${fieldComponents}
      <Button type="submit">Submit</Button>
    </form>
  )
}`;
    }

    static table(props) {
        const { headers = [], rows = [] } = props;
        return `
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from "@/components/ui/table"

export function TableDemo() {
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

    static alert(props) {
        const { title = 'Alert', description = 'This is an alert', variant = 'default' } = props;
        return `
import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert"

export function AlertDemo() {
  return (
    <Alert variant="${variant}">
      <AlertTitle>${title}</AlertTitle>
      <AlertDescription>${description}</AlertDescription>
    </Alert>
  )
}`;
    }
}

/**
 * État de l'agent
 */
class AgentState {
    constructor() {
        this.messages = [];
        this.userRequest = '';
        this.jsCode = null;
        this.jsOutput = null;
        this.d3Chart = null;
        this.shadcnComponent = null;
        this.finalResponse = null;
        this.errors = [];
    }
}

/**
 * Agent JS Viz
 */
export class JSVizAgent {
    constructor() {
        this.repl = new SecureJavaScriptREPL();
        this.llm = new ChatOpenAI({
            openAIApiKey: SYNTHETIC_API_KEY,
            configuration: {
                baseURL: SYNTHETIC_BASE_URL
            },
            modelName: DEEPSEEK_MODEL,
            temperature: 0.7
        });

        this.graph = this.buildGraph();
    }

    buildGraph() {
        const workflow = new StateGraph({
            channels: {
                messages: { value: (x, y) => x.concat(y), default: () => [] },
                userRequest: { value: (x, y) => y ?? x, default: () => '' },
                jsCode: { value: (x, y) => y ?? x, default: () => null },
                jsOutput: { value: (x, y) => y ?? x, default: () => null },
                d3Chart: { value: (x, y) => y ?? x, default: () => null },
                shadcnComponent: { value: (x, y) => y ?? x, default: () => null },
                finalResponse: { value: (x, y) => y ?? x, default: () => null },
                errors: { value: (x, y) => x.concat(y), default: () => [] }
            }
        });

        // Nœuds
        workflow.addNode('analyze', this.analyzeRequest.bind(this));
        workflow.addNode('execute_js', this.executeJS.bind(this));
        workflow.addNode('generate_d3', this.generateD3.bind(this));
        workflow.addNode('generate_shadcn', this.generateShadcn.bind(this));
        workflow.addNode('format_response', this.formatResponse.bind(this));

        // Edges
        workflow.addEdge('__start__', 'analyze');
        workflow.addConditionalEdges(
            'analyze',
            this.routeAfterAnalysis.bind(this),
            {
                'execute_js': 'execute_js',
                'generate_d3': 'generate_d3',
                'generate_shadcn': 'generate_shadcn',
                'format_response': 'format_response'
            }
        );
        workflow.addEdge('execute_js', 'format_response');
        workflow.addEdge('generate_d3', 'format_response');
        workflow.addEdge('generate_shadcn', 'format_response');
        workflow.addEdge('format_response', END);

        return workflow.compile();
    }

    async analyzeRequest(state) {
        console.log('[JSViz] Analyzing request...');

        const prompt = `Tu es un expert en JavaScript, D3.js et Shadcn/UI.

Requête utilisateur: ${state.userRequest}

Analyse la requête et détermine:
1. Si du code JavaScript doit être exécuté
2. Si un graphique D3.js doit être généré
3. Si un composant Shadcn/UI doit être généré

Réponds en JSON:
{
    "needs_js": true/false,
    "needs_d3": true/false,
    "needs_shadcn": true/false,
    "d3_type": "bar|line|pie|scatter|area" (si needs_d3),
    "shadcn_type": "button|card|dialog|form|table|alert" (si needs_shadcn),
    "approach": "description de l'approche",
    "js_code": "code JavaScript si nécessaire"
}`;

        try {
            const response = await this.llm.invoke(prompt);
            const analysis = JSON.parse(response.content.match(/\{[\s\S]*\}/)[0]);

            return {
                ...state,
                messages: [...state.messages, { role: 'analysis', content: analysis }]
            };
        } catch (error) {
            console.error('[JSViz] Analysis error:', error);
            return {
                ...state,
                errors: [...state.errors, error.message]
            };
        }
    }

    routeAfterAnalysis(state) {
        const lastMessage = state.messages[state.messages.length - 1];
        if (!lastMessage || lastMessage.role !== 'analysis') {
            return 'format_response';
        }

        const analysis = lastMessage.content;

        if (analysis.needs_d3) return 'generate_d3';
        if (analysis.needs_shadcn) return 'generate_shadcn';
        if (analysis.needs_js) return 'execute_js';

        return 'format_response';
    }

    async executeJS(state) {
        console.log('[JSViz] Executing JavaScript...');

        const lastMessage = state.messages[state.messages.length - 1];
        const analysis = lastMessage.content;

        if (!analysis.js_code) {
            return state;
        }

        const result = this.repl.execute(analysis.js_code);

        return {
            ...state,
            jsCode: analysis.js_code,
            jsOutput: result.success ? result.output || JSON.stringify(result.result) : result.error
        };
    }

    async generateD3(state) {
        console.log('[JSViz] Generating D3 chart...');

        const lastMessage = state.messages[state.messages.length - 1];
        const analysis = lastMessage.content;

        // Données d'exemple (à personnaliser selon la requête)
        const sampleData = [
            { label: 'A', value: 30, x: 10, y: 20 },
            { label: 'B', value: 80, x: 20, y: 40 },
            { label: 'C', value: 45, x: 30, y: 30 },
            { label: 'D', value: 60, x: 40, y: 50 },
            { label: 'E', value: 20, x: 50, y: 25 }
        ];

        const chartHTML = D3Generator.generateChart(
            analysis.d3_type || 'bar',
            sampleData,
            { width: 800, height: 400 }
        );

        // Sauvegarder le fichier
        const outputPath = path.join(__dirname, '../../output/d3-chart.html');
        await fs.mkdir(path.dirname(outputPath), { recursive: true });
        await fs.writeFile(outputPath, chartHTML);

        return {
            ...state,
            d3Chart: chartHTML,
            messages: [...state.messages, {
                role: 'system',
                content: `Chart saved to: ${outputPath}`
            }]
        };
    }

    async generateShadcn(state) {
        console.log('[JSViz] Generating Shadcn component...');

        const lastMessage = state.messages[state.messages.length - 1];
        const analysis = lastMessage.content;

        const componentCode = ShadcnGenerator.generateComponent(
            analysis.shadcn_type || 'button',
            analysis.shadcn_props || {}
        );

        // Sauvegarder le fichier
        const outputPath = path.join(__dirname, '../../output/shadcn-component.tsx');
        await fs.mkdir(path.dirname(outputPath), { recursive: true });
        await fs.writeFile(outputPath, componentCode);

        return {
            ...state,
            shadcnComponent: componentCode,
            messages: [...state.messages, {
                role: 'system',
                content: `Component saved to: ${outputPath}`
            }]
        };
    }

    async formatResponse(state) {
        console.log('[JSViz] Formatting response...');

        let response = '';

        if (state.jsCode) {
            response += '**Code JavaScript exécuté:**\n```javascript\n' + state.jsCode + '\n```\n\n';
        }

        if (state.jsOutput) {
            response += '**Résultat:**\n```\n' + state.jsOutput + '\n```\n\n';
        }

        if (state.d3Chart) {
            response += '**Graphique D3.js généré:**\n';
            response += 'Fichier sauvegardé: `output/d3-chart.html`\n\n';
        }

        if (state.shadcnComponent) {
            response += '**Composant Shadcn/UI généré:**\n```tsx\n' + state.shadcnComponent + '\n```\n';
            response += 'Fichier sauvegardé: `output/shadcn-component.tsx`\n\n';
        }

        if (state.errors.length > 0) {
            response += '**Erreurs:**\n';
            state.errors.forEach(err => response += `- ❌ ${err}\n`);
        }

        return {
            ...state,
            finalResponse: response || 'Requête traitée avec succès.'
        };
    }

    async processRequest(userRequest) {
        const initialState = {
            messages: [],
            userRequest,
            jsCode: null,
            jsOutput: null,
            d3Chart: null,
            shadcnComponent: null,
            finalResponse: null,
            errors: []
        };

        try {
            const result = await this.graph.invoke(initialState);
            return {
                success: true,
                response: result.finalResponse,
                jsCode: result.jsCode,
                jsOutput: result.jsOutput,
                d3Chart: result.d3Chart,
                shadcnComponent: result.shadcnComponent,
                errors: result.errors
            };
        } catch (error) {
            console.error('[JSViz] Error:', error);
            return {
                success: false,
                error: error.message,
                errors: [error.message]
            };
        }
    }
}

// Export singleton
export const jsVizAgent = new JSVizAgent();
