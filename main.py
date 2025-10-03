#!/usr/bin/env python
import os
import yaml
from constructs import Construct
from cdktf import App, TerraformStack, TerraformProvider
from imports.azurerm.provider import AzurermProvider
from imports.azurerm.data_azurerm_resource_group import DataAzurermResourceGroup
from imports.azurerm.service_plan import ServicePlan
from imports.azurerm.linux_function_app import LinuxFunctionApp
from imports.azurerm.storage_account import StorageAccount


def load_config():
    """Load configuration from config.yaml"""
    environment = os.getenv("ENVIRONMENT", "dev")
    
    with open("config.yaml", "r") as f:
        config = yaml.safe_load(f)
    
    if environment not in config["environments"]:
        raise ValueError(f"Environment '{environment}' not found in config.yaml")
    
    return config["environments"][environment]


class MyStack(TerraformStack):
    def __init__(self, scope: Construct, id: str):
        super().__init__(scope, id)
        
        # Load configuration from YAML file
        config = load_config()
        
        # Configure the Azure Provider with required features block
        provider = AzurermProvider(self, "Azure",
            features=[{}],  # Empty features block in list format
            subscription_id="97c2df03-32dc-493a-9864-8941135c42dd",
            tenant_id="3910c0ea-73f9-4ef3-81b5-1321a7736030",
            use_cli=True,
            resource_provider_registrations="none"  # Skip resource provider registration
        )
        
        # Reference existing Resource Group
        resource_group = DataAzurermResourceGroup(self, "rg",
            name=config["resource_group"]
        )
        
        # Create Storage Account (required for Function Apps)
        storage_account = StorageAccount(self, "storage",
            name=config["storage_account"],
            resource_group_name=resource_group.name,
            location=config["location"],
            account_tier="Standard",
            account_replication_type="LRS"
        )
        
        # Create App Service Plan for Function App
        app_service_plan = ServicePlan(self, "asp",
            name=config["app_service_plan"],
            resource_group_name=resource_group.name,
            location=config["location"],  # Use explicit location from config
            os_type="Linux",
            sku_name="Y1"  # Consumption plan for Azure Functions
        )
        
        # Create Linux Function App (supports Python)
        function_app = LinuxFunctionApp(self, "func",
            name=config["function_app"],
            resource_group_name=resource_group.name,
            location=config["location"],  # Use explicit location from config
            service_plan_id=app_service_plan.id,
            storage_account_name=storage_account.name,
            storage_account_access_key=storage_account.primary_access_key,
            
            # Function App configuration
            site_config={
                "application_stack": {
                    "python_version": "3.11"
                }
            },
            
            # App settings for Function App
            app_settings={
                "FUNCTIONS_WORKER_RUNTIME": "python",
                "FUNCTIONS_EXTENSION_VERSION": "~4",
                "AzureWebJobsFeatureFlags": "EnableWorkerIndexing"
            }
        )


app = App()
MyStack(app, "azure-test")

app.synth()
