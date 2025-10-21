# PDF Extractor Service

HTTP service for extracting tables from PDF files using pdfplumber.

## Features

- ✅ Extract tables from PDF files
- ✅ Handle empty cells correctly
- ✅ Return structured JSON data
- ✅ Docker support
- ✅ Health check endpoint

## Quick Start

### Local Development

```bash
pip install -r requirements.txt
python app.py
```

Service runs on: `http://localhost:5000`

### Docker

```bash
docker build -t pdf-extractor .
docker run -p 5000:5000 pdf-extractor
```

### Docker Compose

```bash
docker-compose up -d
```

## API Endpoints

### Health Check

```bash
GET /health
```

Response:
```json
{"status": "healthy"}
```

### Extract Table

```bash
POST /extract-table
Content-Type: application/json

{
  "pdf_base64": "JVBERi0xLjQK..."
}
```

Response:
```json
{
  "success": true,
  "products": [
    {
      "name": "HAMBURGUESA DE POLLASTRE GRANEL",
      "unitats": 60,
      "safates": 0,
      "quilos": 0,
      "caixes": 0
    }
  ],
  "product_count": 23
}
```

## Deployment

### Prerequisites

- Docker installed
- Docker Compose installed

### Steps

1. Clone repository
2. Create Docker network:
   ```bash
   docker network create n8n-network
   ```
3. Deploy:
   ```bash
   docker-compose up -d
   ```
4. Verify:
   ```bash
   curl http://localhost:5000/health
   ```

## Troubleshooting

### Service won't start
```bash
docker-compose logs pdf-extractor
```

### Port already in use
Edit `docker-compose.yml`:
```yaml
ports:
  - "5001:5000"
```

### Permission denied
```bash
sudo usermod -aG docker $USER
newgrp docker
```

## License

MIT

