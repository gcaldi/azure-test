# Azure Infrastructure Management with CDK for Terraform

This project provides infrastructure-as-code for Azure resources using CDK for Terraform (cdktf) with Python, featuring environment-based configuration management and automated deployment workflows.

## 🏗️ Project Architecture

```
azure-test/
├── 📁 Infrastructure Code
│   ├── main.py              # CDK for Terraform stack definition
│   ├── config.yaml          # Environment-specific configurations
│   ├── deploy.sh            # Deployment automation script
│   ├── requirements.txt     # Python dependencies for infrastructure
│   └── cdktf.json          # CDK for Terraform project configuration
│
├── 📁 Function Application Code
│   └── function-app/
│       ├── host.json                    # Function app runtime configuration
│       ├── requirements.txt             # Python dependencies for functions
│       ├── README.md                    # Function app documentation
│       └── HttpTriggerFunction/         # Individual function
│           ├── function.json           # Function binding configuration
│           └── __init__.py            # Python function implementation
│
├── 📁 Generated & Build Files
│   ├── imports/             # Generated Terraform provider bindings
│   ├── cdktf.out/          # Generated Terraform configurations
│   └── .venv/              # Python virtual environment
│
└── 📁 Configuration Files
    ├── .env.example        # Environment variables template
    ├── .gitignore         # Git ignore patterns
    └── Pipfile*           # Pipenv configuration files
```

## 🌍 Infrastructure Components

### Current Azure Resources

1. **App Service Plan** (`ServicePlan`)
   - **Purpose**: Hosting plan for Azure Functions
   - **Configuration**: Linux-based, Consumption tier (Y1 SKU)
   - **Scaling**: Serverless, pay-per-execution model

2. **Linux Function App** (`LinuxFunctionApp`)
   - **Runtime**: Python 3.11
   - **Trigger**: HTTP-triggered functions
   - **Authentication**: Function-level authentication
   - **Features**: Built-in logging and monitoring

3. **Resource Group** (Data Source)
   - **Purpose**: Logical container for Azure resources
   - **Management**: References existing resource groups per environment

### Function Details

**HttpTriggerFunction**:
- **Endpoint**: `https://{function-app-name}.azurewebsites.net/api/HttpTriggerFunction`
- **Methods**: GET, POST
- **Parameters**: `name` (query string or JSON body)
- **Response**: JSON with greeting, timestamp, and request metadata
- **Authentication**: Function key required

## 🔧 Environment Configuration

### Supported Environments

| Environment | Resource Group | Function App | App Service Plan | Location |
|-------------|----------------|--------------|------------------|----------|
| **dev** | `data-platform-dev-rg` | `func-azure-dev-001` | `asp-azure-dev-001` | East US |
| **staging** | `data-platform-staging-rg` | `func-azure-staging-001` | `asp-azure-staging-001` | East US |
| **prod** | `data-platform-prod-rg` | `func-azure-prod-001` | `asp-azure-prod-001` | East US |

### Configuration Management

**config.yaml Structure**:
```yaml
environments:
  {env_name}:
    resource_group: "resource-group-name"
    function_app: "function-app-name"
    app_service_plan: "app-service-plan-name"
    location: "Azure Region"
```

**Environment Variable**:
- `ENVIRONMENT`: Controls which environment configuration to use (default: `dev`)
- `PIPENV_VERBOSITY`: Controls Pipenv output verbosity (set to `-1` to suppress warnings)

## 🚀 Getting Started

### Prerequisites

1. **Azure CLI** (authenticated)
   ```bash
   az login
   az account set --subscription "your-subscription-id"
   ```

2. **Python 3.12+** with virtual environment
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Linux/Mac
   # or
   .venv\Scripts\activate     # Windows
   ```

3. **Node.js** (for CDK for Terraform)
   ```bash
   npm install -g cdktf-cli@latest
   ```

4. **Terraform** (installed automatically by cdktf)

### Installation

1. **Clone and setup the project**:
   ```bash
   git clone <repository-url>
   cd azure-test
   ```

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Install CDK for Terraform dependencies**:
   ```bash
   cdktf get
   ```

4. **Configure environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env with your values
   export PIPENV_VERBOSITY=-1  # Optional: suppress Pipenv warnings
   ```

## 📋 Command Reference

### Infrastructure Management

#### Deployment Script (`./deploy.sh`)

**Syntax**: `./deploy.sh <environment> <action>`

**Available Environments**: `dev`, `staging`, `prod`

**Available Actions**:

| Action | Command | Description |
|--------|---------|-------------|
| **synth** | `./deploy.sh dev synth` | Generate Terraform configuration files |
| **plan** | `./deploy.sh dev plan` | Show planned infrastructure changes |
| **deploy** | `./deploy.sh dev deploy` | Deploy infrastructure to Azure |
| **destroy** | `./deploy.sh dev destroy` | Destroy all infrastructure resources |
| **diff** | `./deploy.sh dev diff` | Show differences between current and planned state |

**Examples**:
```bash
# Generate Terraform files for dev environment
./deploy.sh dev synth

# Plan changes for production environment
./deploy.sh prod plan

# Deploy staging infrastructure
./deploy.sh staging deploy

# Show differences in dev environment
./deploy.sh dev diff

# Destroy dev environment resources
./deploy.sh dev destroy
```

#### Direct CDK for Terraform Commands

```bash
# Generate provider bindings
cdktf get

# Synthesize Terraform code
ENVIRONMENT=dev cdktf synth

# Deploy infrastructure
ENVIRONMENT=prod cdktf deploy

# Destroy infrastructure
ENVIRONMENT=staging cdktf destroy
```

### Function App Development

#### Local Development

1. **Install Azure Functions Core Tools**:
   ```bash
   npm install -g azure-functions-core-tools@4 --unsafe-perm true
   ```

2. **Start local development server**:
   ```bash
   cd function-app
   func start
   ```

3. **Test function locally**:
   ```bash
   # GET request with query parameter
   curl "http://localhost:7071/api/HttpTriggerFunction?name=LocalTest"
   
   # POST request with JSON body
   curl -X POST "http://localhost:7071/api/HttpTriggerFunction" \
        -H "Content-Type: application/json" \
        -d '{"name": "LocalTest"}'
   ```

#### Function Deployment

1. **Deploy infrastructure first**:
   ```bash
   ./deploy.sh dev deploy
   ```

2. **Deploy function code**:
   ```bash
   cd function-app
   func azure functionapp publish func-azure-dev-001
   ```

3. **Test deployed function**:
   ```bash
   # Get function URL and key from Azure portal or CLI
   az functionapp function show \
     --resource-group data-platform-dev-rg \
     --name func-azure-dev-001 \
     --function-name HttpTriggerFunction
   ```

## 🔍 Troubleshooting

### Common Issues

**1. Environment not found**:
```bash
❌ Environment 'dev' not found in config.yaml
```
- **Solution**: Ensure `config.yaml` has correct indentation and environment exists

**2. Import resolution errors**:
```bash
Import "imports.azurerm.service_plan" could not be resolved
```
- **Solution**: Run `cdktf get` to regenerate provider bindings

**3. Azure authentication errors**:
```bash
Error: building AzureRM Client: obtain subscription
```
- **Solution**: Run `az login` and ensure correct subscription is selected

**4. Pipenv warnings**:
```bash
Courtesy Notice: Pipenv found itself running within a virtual environment
```
- **Solution**: Set `export PIPENV_VERBOSITY=-1` or ignore (harmless)

### Debugging Commands

```bash
# Check Azure CLI authentication
az account show

# Validate Terraform configuration
cd cdktf.out/stacks/azure-test
terraform validate

# Check function app logs
az webapp log tail --name func-azure-dev-001 --resource-group data-platform-dev-rg

# List Azure resources
az resource list --resource-group data-platform-dev-rg --output table
```

## 🔒 Security Considerations

1. **Function Authentication**: Functions require function keys by default
2. **Resource Access**: Uses Azure managed identities where possible
3. **Environment Isolation**: Separate resource groups per environment
4. **Secrets Management**: Use Azure Key Vault for sensitive configurations

## 📊 Monitoring & Logging

- **Application Insights**: Automatically enabled for function telemetry
- **Azure Monitor**: Built-in monitoring for all Azure resources
- **Function Logs**: Accessible via Azure portal or CLI
- **Terraform State**: Stored locally (consider remote state for production)

## 🔄 CI/CD Integration

This project is ready for CI/CD integration with:
- **GitHub Actions**: Use provided deployment scripts
- **Azure DevOps**: Compatible with pipeline YAML
- **Environment Promotion**: Use different environments for dev → staging → prod

## 📚 Additional Resources

- [CDK for Terraform Documentation](https://developer.hashicorp.com/terraform/cdktf)
- [Azure Functions Python Developer Guide](https://docs.microsoft.com/en-us/azure/azure-functions/functions-reference-python)
- [Azure CLI Reference](https://docs.microsoft.com/en-us/cli/azure/)
- [Terraform Azure Provider](https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs)

---

**Generated by GitHub Copilot on August 11, 2025**
**Last Updated**: Infrastructure migrated from Storage Account to Function App with HTTP trigger
