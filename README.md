# Docling Service

A simple microservice wrapping the [Docling](https://github.com/DS4SD/docling) library in a FastAPI application. This service exposes an endpoint to convert documents (PDFs, etc.) into Markdown, designed to be used as a sidecar service in an n8n + Docker environment.

## Logic / Architecture

- **FastAPI**: Provides a robust and fast web server.
- **Docling**: Handles the intelligent conversion of documents to Markdown.
- **Docker**: Containerized for easy deployment and isolation.

## API Endpoints

### `GET /health`

Checks if the service is running.

**Response:**
```json
{
  "status": "ok",
  "service": "docling-service"
}
```

### `POST /convert`

Accepts a file upload and returns the converted Markdown.

**Request:**
- `Content-Type`: `multipart/form-data`
- Body: `file` (binary)

**Response:**
```json
{
  "markdown": "# Processed Document Title\n\nContent..."
}
```

## Setup & Deployment

### 1. Build and Run Standalone

```bash

docker build -t docling-service .
docker run -p 8000:8000 docling-service
```

### 2. Integrate with Docker Compose

Add the provided `docker-compose.override.yml` content to your existing `docker-compose.yml` or use it as an override file.

**Important**: Ensure the `n8n_ai` network exists or is defined in your main Compose file.

```bash
# Create network if it doesn't exist
docker network create n8n_ai

# Run with override
docker-compose -f docker-compose.yml -f docker-compose.override.yml up -d --build
```

### 3. Usage in n8n

Use the **HTTP Request** node:
- **Method**: POST
- **URL**: `http://docling:8000/convert` (if using the service name `docling` in the same Docker network)
- **Body Content Type**: multipart/form-data
- **Form Parameters**:
    - Name: `file`
    - Value: `{{$binary.data}}` (or reference your binary input data)
