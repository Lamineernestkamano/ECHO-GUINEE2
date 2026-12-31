# Décisions techniques initiales

1. Monorepo pour regrouper mobile, backend, administration et infrastructure.
2. API REST FastAPI comme contrat commun.
3. PostgreSQL comme base serveur ; SQLite côté mobile.
4. MinIO pour les objets audio et images, sans y stocker les preuves de consentement publiquement.
5. Les données linguistiques ne sont pas inventées : les langues et contenus seront ajoutés avec provenance et validation.
6. Les statuts de validation et de synchronisation sont distincts.
7. Les créations automatiques de schéma ne sont qu'un raccourci de développement ; Alembic sera obligatoire avant déploiement.
