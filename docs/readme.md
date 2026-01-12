# Messagerie instantanée

On veut une application web de messagerie instantannée utilisant des web sockets, permettant à X utilisateurs connectés de parler dans un canal public (broadcast), et aussi d'avoir des discussions privées avec tous les autres utilisateurs.

L'utilisateur est invité à choisir un pseudo en arrivant sur l'app, il n'y a pas de connexion particulière.

La stack technique est la suivante :

- Backend Python Fastapi
- Frontend VueJs TypeScript + Pinia + Router
- Postgres

On veut un dockerfile de prod pour le front, et un pour le back.
On veut aussi un docker compose adapté à un déploiement Swarm.

Le but est de limiter l'over engineering et de garder un code simple.
