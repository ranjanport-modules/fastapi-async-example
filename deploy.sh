#!/bin/bash

# FastAPI Deployment Script
# Usage: ./deploy.sh [environment]

set -e  # Exit on error

ENVIRONMENT=${1:-production}

echo "🚀 Deploying FastAPI application ($ENVIRONMENT environment)..."

# Check if Docker is running
if ! docker info >/dev/null 2>&1; then
    echo "❌ Docker is not running. Please start Docker and try again."
    exit 1
fi

# Build and deploy based on environment
if [ "$ENVIRONMENT" = "production" ]; then
    echo "🔧 Building production Docker image..."
    docker build -t ${PROJECT_NAME}-prod .

    echo "🚀 Starting production container..."
    docker run -d --name ${PROJECT_NAME}-prod \
        -p 8000:8000 \
        -e DEBUG=False \
        ${PROJECT_NAME}-prod

    echo "✅ Production deployment complete!"
    echo "🌐 Application running at http://localhost:8000"
elif [ "$ENVIRONMENT" = "development" ]; then
    echo "🔧 Starting development environment with docker-compose..."
    docker-compose up --build
else
    echo "❌ Unknown environment: $ENVIRONMENT"
    echo "Usage: ./deploy.sh [production|development]"
    exit 1
fi
