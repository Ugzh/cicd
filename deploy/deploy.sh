#!/bin/bash

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ENV_FILE="${SCRIPT_DIR}/.env"

if [ ! -f "$ENV_FILE" ]; then
    echo "Error: .env file not found at $ENV_FILE"
    echo "Please create it from .env.example"
    exit 1
fi

echo "Loading environment variables from $ENV_FILE"
set -a
source "$ENV_FILE"
set +a

echo "Deploying stack 'chat' with Docker Swarm..."
docker stack deploy -c "${SCRIPT_DIR}/docker-compose.yml" chat

echo ""
echo "Deployment complete!"
echo ""
echo "Useful commands:"
echo "  docker stack ps chat              # Check stack status"
echo "  docker service ls                 # List services"
echo "  docker service logs chat_backend  # View backend logs"
echo "  docker service logs chat_frontend # View frontend logs"
echo "  docker stack rm chat              # Remove the stack"
