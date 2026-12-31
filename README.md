# ECHO GUINÉE

Plateforme participative de collecte, de préservation et de valorisation des données linguistiques guinéennes.

## État actuel

Phase 1 — fondations backend :
- API FastAPI initialisée.
- Configuration par variables d'environnement.
- Modèles initiaux `Language` et `Contribution`.
- Routes de santé, langues et contributions.
- PostgreSQL et MinIO définis dans Docker Compose.
- SQLite utilisable localement pour un premier démarrage sans Docker.

Les fonctions d'authentification, de consentement versionné, de stockage audio, de validation scientifique, de synchronisation offline-first et d'export sont à développer. Elles ne sont pas présentées comme déjà opérationnelles.

## Prérequis

- Python 3.11 ou supérieur (Python 3.13 convient).
- Docker Desktop (facultatif pour le premier démarrage SQLite).

## Démarrage local rapide (SQLite)

Depuis le dossier `backend` :

```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
# Pour SQLite, remplacer DATABASE_URL dans .env par :
# DATABASE_URL=sqlite:///./echo_guinee.db
uvicorn app.main:app --reload
```

Documentation interactive : http://127.0.0.1:8000/docs
Contrôle de santé : http://127.0.0.1:8000/api/v1/health

## Démarrer PostgreSQL et MinIO

Depuis le dossier `infrastructure` :

```powershell
docker compose up -d
```

Puis configurer dans `backend/.env` :

```env
DATABASE_URL=postgresql+psycopg://echo:echo_dev_password@localhost:5432/echo_guinee
```

Redémarrer l'API.

## Routes initiales

- `GET /api/v1/health`
- `GET /api/v1/languages`
- `POST /api/v1/languages`
- `GET /api/v1/contributions`
- `POST /api/v1/contributions`

## Important

Les créations automatiques de tables sont limitées au mode développement. Avant toute mise en production, remplacer ce mécanisme par des migrations Alembic, ajouter l'authentification et définir les politiques de sécurité, de consentement et de conservation des données.
