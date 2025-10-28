#!/bin/bash
set -e

# Build and start the services in detached mode
echo "Building and starting production services..."
docker compose -f docker-compose.prod.yml up --build -d

echo "Deployment complete."
