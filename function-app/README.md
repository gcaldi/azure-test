# Azure Functions Python Project

This directory contains the Python code for your Azure Functions.

## Structure

```
function-app/
├── host.json                      # Function app configuration
├── requirements.txt               # Python dependencies
└── HttpTriggerFunction/           # Individual function directory
    ├── function.json             # Function binding configuration
    └── __init__.py              # Function implementation
```

## Local Development

1. Install Azure Functions Core Tools:
   ```bash
   npm install -g azure-functions-core-tools@4 --unsafe-perm true
   ```

2. Start the function locally:
   ```bash
   cd function-app
   func start
   ```

3. Test the function:
   ```bash
   curl "http://localhost:7071/api/HttpTriggerFunction?name=Test"
   ```

## Deployment

The function code will be deployed when you run:
```bash
./deploy.sh dev deploy
```

## Function Description

**HttpTriggerFunction**: A simple HTTP-triggered function that:
- Accepts GET and POST requests
- Takes a 'name' parameter from query string or JSON body
- Returns a JSON response with greeting and metadata
- Includes timestamp and request information
