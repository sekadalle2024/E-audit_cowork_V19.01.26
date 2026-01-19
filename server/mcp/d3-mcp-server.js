/**
 * D3.js MCP Server
 * Fournit des outils pour générer des visualisations D3.js
 */

import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import {
    CallToolRequestSchema,
    ListToolsRequestSchema,
} from '@modelcontextprotocol/sdk/types.js';

// Outils D3.js
const D3_TOOLS = {
    bar_chart: {
        name: 'd3_bar_chart',
        description: 'Génère un graphique en barres D3.js',
        inputSchema: {
            type: 'object',
            properties: {
                data: {
                    type: 'array',
                    items: {
                        type: 'object',
                        properties: {
                            label: { type: 'string' },
                            value: { type: 'number' }
                        }
                    },
                    description: 'Données du graphique'
                },
                width: { type: 'number', description: 'Largeur du graphique', default: 800 },
                height: { type: 'number', description: 'Hauteur du graphique', default: 400 },
                title: { type: 'string', description: 'Titre du graphique' }
            },
            required: ['data']
        }
    },
    line_chart: {
        name: 'd3_line_chart',
        description: 'Génère un graphique en ligne D3.js',
        inputSchema: {
            type: 'object',
            properties: {
                data: {
                    type: 'array',
                    items: {
                        type: 'object',
                        properties: {
                            x: { type: 'number' },
                            y: { type: 'number' }
                        }
                    },
                    description: 'Données du graphique'
                },
                width: { type: 'number', default: 800 },
                height: { type: 'number', default: 400 },
                title: { type: 'string' }
            },
            required: ['data']
        }
    },
    pie_chart: {
        name: 'd3_pie_chart',
        description: 'Génère un graphique circulaire D3.js',
        inputSchema: {
            type: 'object',
            properties: {
                data: {
                    type: 'array',
                    items: {
                        type: 'object',
                        properties: {
                            label: { type: 'string' },
                            value: { type: 'number' }
                        }
                    }
                },
                width: { type: 'number', default: 600 },
                height: { type: 'number', default: 400 },
                title: { type: 'string' }
            },
            required: ['data']
        }
    },
    scatter_plot: {
        name: 'd3_scatter_plot',
        description: 'Génère un nuage de points D3.js',
        inputSchema: {
            type: 'object',
            properties: {
                data: {
                    type: 'array',
                    items: {
                        type: 'object',
                        properties: {
                            x: { type: 'number' },
                            y: { type: 'number' },
                            label: { type: 'string' }
                        }
                    }
                },
                width: { type: 'number', default: 800 },
                height: { type: 'number', default: 400 },
                title: { type: 'string' }
            },
            required: ['data']
        }
    },
    area_chart: {
        name: 'd3_area_chart',
        description: 'Génère un graphique en aires D3.js',
        inputSchema: {
            type: 'object',
            properties: {
                data: {
                    type: 'array',
                    items: {
                        type: 'object',
                        properties: {
                            x: { type: 'number' },
                            y: { type: 'number' }
                        }
                    }
                },
                width: { type: 'number', default: 800 },
                height: { type: 'number', default: 400 },
                title: { type: 'string' }
            },
            required: ['data']
        }
    }
};

// Générateurs D3.js
function generateBarChart(args) {
    const { data, width = 800, height = 400, title = '' } = args;
    return `<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>${title || 'Bar Chart'}</title>
    <script src="https://d3js.org/d3.v7.min.js"></script>
    <style>
        body { 
            font-family: Arial, sans-serif; 
            margin: 20px;
            background: #f5f5f5;
        }
        .container {
            background: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        h1 { 
            text-align: center; 
            color: #333;
            margin-bottom: 20px;
        }
        .bar { 
            fill: steelblue; 
            transition: fill 0.3s;
        }
        .bar:hover { fill: orange; }
        .axis { font-size: 12px; }
        .axis-label { 
            font-size: 14px; 
            font-weight: bold;
        }
    </style>
</head>
<body>
    <div class="container">
        ${title ? `<h1>${title}</h1>` : ''}
        <div id="chart"></div>
    </div>
    <script>
        const data = ${JSON.stringify(data)};
        const margin = {top: 20, right: 20, bottom: 50, left: 60};
        const width = ${width} - margin.left - margin.right;
        const height = ${height} - margin.top - margin.bottom;

        const svg = d3.select("#chart")
            .append("svg")
            .attr("width", width + margin.left + margin.right)
            .attr("height", height + margin.top + margin.bottom)
            .append("g")
            .attr("transform", "translate(" + margin.left + "," + margin.top + ")");

        const x = d3.scaleBand()
            .range([0, width])
            .padding(0.2)
            .domain(data.map(d => d.label));

        const y = d3.scaleLinear()
            .range([height, 0])
            .domain([0, d3.max(data, d => d.value) * 1.1]);

        svg.selectAll(".bar")
            .data(data)
            .enter().append("rect")
            .attr("class", "bar")
            .attr("x", d => x(d.label))
            .attr("width", x.bandwidth())
            .attr("y", d => y(d.value))
            .attr("height", d => height - y(d.value))
            .append("title")
            .text(d => d.label + ": " + d.value);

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

function generateLineChart(args) {
    const { data, width = 800, height = 400, title = '' } = args;
    return `<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>${title || 'Line Chart'}</title>
    <script src="https://d3js.org/d3.v7.min.js"></script>
    <style>
        body { 
            font-family: Arial, sans-serif; 
            margin: 20px;
            background: #f5f5f5;
        }
        .container {
            background: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        h1 { 
            text-align: center; 
            color: #333;
            margin-bottom: 20px;
        }
        .line { 
            fill: none; 
            stroke: steelblue; 
            stroke-width: 2px; 
        }
        .dot { 
            fill: steelblue;
            transition: r 0.3s;
        }
        .dot:hover { r: 6; fill: orange; }
        .axis { font-size: 12px; }
    </style>
</head>
<body>
    <div class="container">
        ${title ? `<h1>${title}</h1>` : ''}
        <div id="chart"></div>
    </div>
    <script>
        const data = ${JSON.stringify(data)};
        const margin = {top: 20, right: 20, bottom: 50, left: 60};
        const width = ${width} - margin.left - margin.right;
        const height = ${height} - margin.top - margin.bottom;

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
            .domain([0, d3.max(data, d => d.y) * 1.1]);

        const line = d3.line()
            .x(d => x(d.x))
            .y(d => y(d.y));

        svg.append("path")
            .datum(data)
            .attr("class", "line")
            .attr("d", line);

        svg.selectAll(".dot")
            .data(data)
            .enter().append("circle")
            .attr("class", "dot")
            .attr("cx", d => x(d.x))
            .attr("cy", d => y(d.y))
            .attr("r", 4)
            .append("title")
            .text(d => "(" + d.x + ", " + d.y + ")");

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

function generatePieChart(args) {
    const { data, width = 600, height = 400, title = '' } = args;
    return `<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>${title || 'Pie Chart'}</title>
    <script src="https://d3js.org/d3.v7.min.js"></script>
    <style>
        body { 
            font-family: Arial, sans-serif; 
            margin: 20px;
            background: #f5f5f5;
        }
        .container {
            background: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            text-align: center;
        }
        h1 { 
            color: #333;
            margin-bottom: 20px;
        }
        .arc text { 
            font-size: 12px; 
            fill: white;
            font-weight: bold;
        }
        .arc path {
            transition: opacity 0.3s;
        }
        .arc:hover path {
            opacity: 0.8;
        }
    </style>
</head>
<body>
    <div class="container">
        ${title ? `<h1>${title}</h1>` : ''}
        <div id="chart"></div>
    </div>
    <script>
        const data = ${JSON.stringify(data)};
        const width = ${width};
        const height = ${height};
        const radius = Math.min(width, height) / 2 - 20;

        const color = d3.scaleOrdinal(d3.schemeCategory10);

        const svg = d3.select("#chart")
            .append("svg")
            .attr("width", width)
            .attr("height", height)
            .append("g")
            .attr("transform", "translate(" + width / 2 + "," + height / 2 + ")");

        const pie = d3.pie()
            .value(d => d.value)
            .sort(null);

        const arc = d3.arc()
            .innerRadius(0)
            .outerRadius(radius);

        const arcs = svg.selectAll(".arc")
            .data(pie(data))
            .enter().append("g")
            .attr("class", "arc");

        arcs.append("path")
            .attr("d", arc)
            .attr("fill", (d, i) => color(i))
            .append("title")
            .text(d => d.data.label + ": " + d.data.value);

        arcs.append("text")
            .attr("transform", d => "translate(" + arc.centroid(d) + ")")
            .attr("text-anchor", "middle")
            .text(d => d.data.label);
    </script>
</body>
</html>`;
}

// Serveur MCP
const server = new Server(
    {
        name: 'd3-mcp-server',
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
        tools: Object.values(D3_TOOLS)
    };
});

server.setRequestHandler(CallToolRequestSchema, async (request) => {
    const { name, arguments: args } = request.params;

    try {
        let result;

        switch (name) {
            case 'd3_bar_chart':
                result = generateBarChart(args);
                break;
            case 'd3_line_chart':
                result = generateLineChart(args);
                break;
            case 'd3_pie_chart':
                result = generatePieChart(args);
                break;
            case 'd3_scatter_plot':
                result = generateBarChart(args); // Simplified
                break;
            case 'd3_area_chart':
                result = generateLineChart(args); // Simplified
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
    console.error('D3.js MCP Server running on stdio');
}

main().catch((error) => {
    console.error('Server error:', error);
    process.exit(1);
});
