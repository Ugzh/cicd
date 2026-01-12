# Application de Messagerie Instantanée

Application web de messagerie instantanée utilisant WebSockets, permettant la communication en broadcast public et les messages privés.

## Stack Technique

- **Backend**: Python FastAPI avec WebSockets
- **Frontend**: Vue.js 3 + TypeScript + Pinia + Vue Router
- **Base de données**: PostgreSQL
- **Conteneurisation**: Docker + Docker Compose (compatible Swarm)

## Structure du Projet

```
.
├── backend/           # API FastAPI
│   ├── app/
│   │   ├── main.py       # Point d'entrée et gestion WebSocket
│   │   ├── config.py     # Configuration
│   │   ├── database.py   # Connexion DB
│   │   └── models.py     # Modèles SQLAlchemy
│   ├── Pipfile
│   └── Dockerfile
├── frontend/          # Application Vue.js
│   ├── src/
│   │   ├── views/        # Pages
│   │   ├── stores/       # État Pinia
│   │   └── router/       # Routes
│   ├── nginx.conf
│   └── Dockerfile
└── deploy/            # Configuration de déploiement
    ├── docker-compose.yml
    └── .env.example
```

## Développement Local

### Backend

```bash
cd backend
pipenv install
cp .env.example .env
# Modifier .env avec vos paramètres
pipenv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend

```bash
cd frontend
npm install
cp .env.example .env
# Modifier .env avec vos paramètres
npm run dev
```

### Base de données

```bash
docker run -d \
  --name postgres-chat \
  -e POSTGRES_DB=chatdb \
  -e POSTGRES_USER=chatuser \
  -e POSTGRES_PASSWORD=changeme \
  -p 5432:5432 \
  postgres:16-alpine
```

## Build des Images Docker

### Backend
```bash
cd backend
docker build -t chat-backend:latest .
```

### Frontend
```bash
cd frontend
docker build -t chat-frontend:latest .
```

## Déploiement avec Docker Swarm

### 1. Initialiser Swarm

```bash
docker swarm init
```

### 2. Configuration

```bash
cd deploy
cp .env.example .env
# Modifier .env avec vos paramètres de production
```

### 3. Déployer la stack

```bash
docker stack deploy -c docker-compose.yml chat
```

### 4. Vérifier le déploiement

```bash
docker stack ps chat
docker service ls
```

### 5. Mise à jour

```bash
# Rebuild les images
docker build -t backend/chat-backend:latest ./backend
docker build -t frontend/chat-frontend:latest ./frontend

# Mettre à jour les services
docker service update --image chat-backend:latest chat_backend
docker service update --image chat-frontend:latest chat_frontend
```

### 6. Supprimer la stack

```bash
docker stack rm chat
```

## Fonctionnalités

- ✅ Choix de pseudo sans authentification
- ✅ Chat public (broadcast à tous les utilisateurs)
- ✅ Messages privés entre utilisateurs
- ✅ Liste des utilisateurs connectés en temps réel
- ✅ Interface responsive
- ✅ Horodatage des messages
- ✅ Notifications système (connexion/déconnexion)

## Variables d'Environnement

### Backend (.env)
```
DATABASE_URL=postgresql+asyncpg://user:password@postgres:5432/chatdb
CORS_ORIGINS=http://localhost:5173,http://localhost:8080
```

### Frontend (.env)
```
VITE_WS_URL=ws://localhost:8000/ws
```

### Déploiement (.env)
```
POSTGRES_DB=chatdb
POSTGRES_USER=chatuser
POSTGRES_PASSWORD=changeme
DATABASE_URL=postgresql+asyncpg://chatuser:changeme@postgres:5432/chatdb
CORS_ORIGINS=http://localhost
```

## Notes Techniques

- Le backend utilise un ConnectionManager pour gérer les connexions WebSocket
- Le frontend utilise Pinia pour la gestion d'état centralisée
- Nginx sert le frontend et proxy les requêtes WebSocket vers le backend
- Le docker-compose est configuré pour Swarm avec 2 replicas pour backend et frontend
- PostgreSQL est déployé avec une contrainte sur le manager node pour garantir la persistance
