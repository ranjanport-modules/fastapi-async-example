#!/bin/bash

# Simple test script for the FastAPI application

set -e

echo "🧪 Running tests..."

# Check if server is running
if ! curl -s http://localhost:8000/health | grep -q "healthy"; then
    echo "❌ Server is not healthy"
    exit 1
fi

# Check if docs are accessible
if ! curl -s -I http://localhost:8000/docs | grep -q "200 OK"; then
    echo "❌ Docs are not accessible"
    exit 1
fi

echo "✅ All tests passed!"
