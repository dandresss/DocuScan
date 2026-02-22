# DocuScan — Plan de 5 Dias

## Estado actual

- [x] Dia 0: readme con arquitectura y estructura
- [ ] **Dia 1: Docker + FastAPI + MongoDB CRUD** ← HOY
- [ ] Dia 2: OCR Worker (Tesseract + Redis Queue)
- [ ] Dia 3: Google Document AI + Retry + Logging
- [ ] Dia 4: Dashboard React/TS
- [ ] Dia 5: CI/CD + K8s manifests

---

## Dia 1 — Detalle

### Objetivo
API Gateway funcional con CRUD de documentos contra MongoDB, todo corriendo en Docker.

### Steps

| # | Tarea | Estado |
|---|-------|--------|
| 1 | Project skeleton + docker-compose.yml | done |
| 2 | FastAPI app scaffold + config (Pydantic BaseSettings, motor client, lifespan) | done |
| 3 | Pydantic schemas (request/response, status enum, ObjectId) | done |
| 4 | Repository pattern para MongoDB | done |
| 5 | Service layer (logica de negocio) | done |
| 6 | API routes (5 endpoints REST + file upload) | done |
| 7 | Error handling middleware | done |
| 8 | Tests con pytest (async, dependency overrides, fixtures) | done |
| 9 | Verificacion end-to-end (docker-compose up + curl/Swagger) | pendiente (needs Docker) |

### Entregable
`docker-compose up` levanta MongoDB + Redis + API. Los 5 endpoints responden correctamente.

---

## Dia 2 — OCR Worker

- rq worker consuming jobs from Redis
- Tesseract adapter (pytesseract)
- Job processor: recibe doc_id, descarga archivo, extrae texto, actualiza MongoDB
- Tests unitarios del worker

## Dia 3 — Google Document AI + Robustez

- GCP Document AI adapter (mismo interfaz que Tesseract)
- Flag de configuracion para elegir motor
- Retry con backoff exponencial
- Logging estructurado (structlog)

## Dia 4 — Dashboard React/TS

- Vite + React 18 + TypeScript + TailwindCSS
- Componentes: DocumentUpload, DocumentList, DocumentView, StatusBadge
- API client (fetch wrapper)
- Polling para estado en tiempo real
- Dockerizar frontend

## Dia 5 — CI/CD + K8s

- GitHub Actions: lint (ruff), test (pytest), build docker images
- Manifiestos K8s basicos (Deployment + Service)
- README final con instrucciones de deploy
