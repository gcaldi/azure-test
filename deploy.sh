#!/bin/bash

# Check if environment parameter is provided
if [ $# -lt 2 ]; then
    echo "Usage: $0 <environment> <action>"
    echo "Example: $0 dev synth"
    echo "Example: $0 prod deploy"
    echo "Available environments: dev, staging, prod"
    echo "Available actions: synth, plan, deploy, destroy, diff"
    exit 1
fi

ENV=$1
ACTION=$2

# Validate environment exists in config.yaml
if ! grep -q "^  $ENV:" config.yaml; then
    echo "❌ Environment '$ENV' not found in config.yaml"
    echo "Available environments:"
    grep "^  [a-z]*:" config.yaml | sed 's/://' | sed 's/^  //'
    exit 1
fi

# Set environment variable
export ENVIRONMENT=$ENV

echo "🚀 Running in $ENVIRONMENT environment"
echo "📋 Configuration loaded from config.yaml"

# Map action to cdktf command
case $ACTION in
    synth)
        echo "🔨 Action: Generate Terraform files"
        cdktf synth
        ;;
    plan)
        echo "🔨 Action: Plan deployment"
        cdktf plan
        ;;
    deploy)
        echo "🔨 Action: Deploy infrastructure"
        cdktf deploy
        ;;
    destroy)
        echo "🔨 Action: Destroy infrastructure"
        cdktf destroy
        ;;
    diff)
        echo "🔨 Action: Show differences"
        cdktf diff
        ;;
    *)
        echo "❌ Unknown action: $ACTION"
        echo "Available actions: synth, plan, deploy, destroy, diff"
        exit 1
        ;;
esac