# DocuScan — Pipeline de Procesamiento de Documentos con OCR

## Objetivo

Proyecto personal de 1 semana para cubrir gaps tecnologicos frente al puesto de Arquitecto de Software IA.

### Gaps que cubre

| Gap                        | Como lo cubre                                              |
|----------------------------|------------------------------------------------------------|
| JavaScript / TypeScript    | Dashboard en React + TypeScript                            |
| React                      | Frontend completo con upload, listado y vista de resultados|
| MongoDB (NoSQL)            | Almacenamiento de documentos y texto extraido              |
| Redis (NoSQL)              | Cola de trabajos asincrona y cache de resultados           |
| Docker / docker-compose    | Cada servicio en su propio contenedor                      |
| GitHub Actions (CI/CD)     | Pipeline de build, lint, test y push de imagenes           |
| Tesseract OCR              | Motor OCR principal (on-premise)                           |
| Google Document AI / Vision AI | Segundo motor OCR via API cloud (opcional/configurable)|
| Microservicios             | Arquitectura explicita con 3 servicios independientes      |
| Kubernetes                 | Manifiestos basicos (Deployment + Service) para el cluster |

## Arquitectura

```
                  +-------------------+
                  |   React / TS      |
                  |   Dashboard       |
                  |   (puerto 3000)   |
                  +---------+---------+
                            |
                            v
                  +---------+---------+
                  |   API Gateway     |
                  |   FastAPI         |
                  |   (puerto 8000)   |
                  +---------+---------+
                       |         |
            +----------+    +----+-------+
            v               v            |
     +------+------+  +-----+------+     |
     |  MongoDB    |  |   Redis    |     |
     |  (docs +    |  |   (cola +  |     |
     |   metadata) |  |    cache)  |     |
     +-------------+  +-----+------+     |
                             |           |
                       +-----+------+    |
                       | OCR Worker |<---+
                       | (Tesseract |
                       |  + GCP)    |
                       +------------+
```

### Servicio 1: API Gateway (Python / FastAPI)

- `POST /documents` — sube PDF/imagen, guarda metadata en MongoDB, encola job en Redis
- `GET /documents` — lista documentos con estado (pending/processing/done/error)
- `GET /documents/{id}` — documento + texto extraido
- `GET /documents/{id}/text` — solo texto plano
- `DELETE /documents/{id}`
- Patron Repository para acceso a MongoDB
- Pydantic v2 para validacion de request/response
- Middleware de error handling centralizado

### Servicio 2: OCR Worker (Python)

- Consume jobs de Redis (rq o celery con Redis broker)
- Extrae texto con **Tesseract** (pytesseract) como motor principal
- Si configurado, envia a **Google Document AI** como segundo motor y compara/fusiona resultados
- Actualiza el documento en MongoDB con el texto extraido y el estado
- Logging estructurado de cada job procesado
- Retry con backoff exponencial en caso de fallo

### Servicio 3: Dashboard (React + TypeScript)

- Upload de documentos (drag & drop)
- Listado con filtros por estado y fecha
- Vista de documento: texto extraido, metadata, motor OCR usado
- Polling o WebSocket para actualizar estado en tiempo real
- Componentes: DocumentList, DocumentUpload, DocumentView, StatusBadge

## Stack

| Capa           | Tecnologia                                    |
|----------------|-----------------------------------------------|
| Frontend       | React 18, TypeScript, Vite, TailwindCSS       |
| API            | FastAPI, Pydantic v2, python-multipart         |
| OCR            | pytesseract, google-cloud-documentai           |
| Cola           | Redis + rq (Redis Queue)                       |
| Base de datos  | MongoDB (motor: pymongo / motor para async)    |
| Contenedores   | Docker, docker-compose                         |
| CI/CD          | GitHub Actions (lint, test, build, push)        |
| K8s (basico)   | Deployment + Service manifests                 |

## Estructura del proyecto

```
docuscan/
├── docker-compose.yml
├── .github/
│   └── workflows/
│       └── ci.yml              # GitHub Actions: lint + test + docker build
├── api/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── app/
│   │   ├── main.py             # FastAPI app
│   │   ├── config.py           # Settings (Pydantic BaseSettings)
│   │   ├── routes/
│   │   │   └── documents.py
│   │   ├── services/
│   │   │   └── document_service.py
│   │   ├── repositories/
│   │   │   └── document_repo.py    # MongoDB repository pattern
│   │   ├── schemas/
│   │   │   └── document.py         # Pydantic models
│   │   └── queue/
│   │       └── publisher.py        # Redis job enqueue
│   └── tests/
├── worker/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── worker/
│   │   ├── main.py             # rq worker entrypoint
│   │   ├── ocr/
│   │   │   ├── tesseract.py    # Tesseract adapter
│   │   │   └── gcp.py          # Google Document AI adapter
│   │   ├── processor.py        # Job handler
│   │   └── config.py
│   └── tests/
├── dashboard/
│   ├── Dockerfile
│   ├── package.json
│   ├── tsconfig.json
│   ├── src/
│   │   ├── App.tsx
│   │   ├── api/
│   │   │   └── client.ts       # API client (fetch wrapper)
│   │   ├── components/
│   │   │   ├── DocumentList.tsx
│   │   │   ├── DocumentUpload.tsx
│   │   │   └── DocumentView.tsx
│   │   └── types/
│   │       └── document.ts     # TypeScript interfaces
│   └── tests/
└── k8s/
    ├── api-deployment.yml
    ├── worker-deployment.yml
    └── dashboard-deployment.yml
```

## Plan diario (5 dias habiles)

| Dia | Entregable                                                      |
|-----|-----------------------------------------------------------------|
| 1   | docker-compose con MongoDB + Redis + FastAPI stub. CRUD de documentos contra MongoDB con repository pattern. Tests con pytest. |
| 2   | OCR Worker: Tesseract adapter, job consumer de Redis, procesamiento end-to-end de un PDF. |
| 3   | Google Document AI adapter (con flag de configuracion). Retry logic. Logging estructurado. |
| 4   | Dashboard React/TS: upload, listado, vista de documento. Dockerizar frontend. |
| 5   | GitHub Actions pipeline (lint, test, build). Manifiestos K8s basicos. README con arquitectura. |

## Patrones de diseno aplicados

- **Repository Pattern** — abstrae MongoDB, permite cambiar a otro store sin tocar la logica
- **Adapter Pattern** — OCR engines (Tesseract, GCP) comparten interfaz, se intercambian por configuracion
- **Producer-Consumer** — API encola, Worker consume, desacoplamiento total
- **Clean Architecture** — capas routes/services/repositories sin dependencias inversas
