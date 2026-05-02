# API REST robuste avec FastAPI

## Fonctionnalites

- Authentification JWT (login OAuth2 password flow)
- CRUD complet sur une ressource Item
- Validation stricte avec Pydantic
- Documentation automatique Swagger/OpenAPI
- Tests d'integration avec Pytest

## Installation

1. Creer un environnement virtuel:
   - Windows PowerShell: `python -m venv .venv; .\.venv\Scripts\Activate.ps1`
2. Installer les dependances:
   - `pip install -r requirements.txt`
3. Copier le fichier d'environnement:
   - `copy .env.example .env`
4. Lancer l'API:
   - `uvicorn app.main:app --reload`

## Documentation

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
- OpenAPI JSON: http://127.0.0.1:8000/openapi.json

## Endpoints principaux

- `POST /auth/register` inscription utilisateur
- `POST /auth/token` connexion et recuperation du JWT
- `GET /items` liste des items de l'utilisateur connecte
- `POST /items` creation d'item
- `GET /items/{item_id}` lecture d'item
- `PUT /items/{item_id}` mise a jour d'item
- `DELETE /items/{item_id}` suppression d'item

## Lancer les tests

- `pytest -q`
# API-REST-avec-FastAPI
