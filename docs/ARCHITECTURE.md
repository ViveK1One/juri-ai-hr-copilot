# Architecture

The backend follows a clean architecture split:
- `domain`: entities and repository interfaces
- `application`: business services and policies
- `infrastructure`: model providers, data stores, integrations
- `api`: FastAPI routes, schemas, auth dependencies

The multi-model layer uses ordered provider failover and captures usage metadata for cost and performance tracking.
