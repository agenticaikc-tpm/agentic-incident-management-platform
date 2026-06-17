# Deployment Guide

## Local Development

### Prerequisites
- Python 3.11+
- pip

### Quick Start
```bash
# Clone the repository
cd agentic-incident-platform

# Install dependencies
pip install -r requirements.txt

# Start the backend API (Terminal 1)
uvicorn backend.main:app --reload --port 8001

# Start the frontend (Terminal 2)
streamlit run frontend/app.py
```

### Access
- **Dashboard**: http://localhost:8501
- **API Docs**: http://localhost:8001/docs
- **Health Check**: http://localhost:8001/health

## Docker

```bash
docker-compose up --build
```

## Environment Variables
| Variable | Default | Description |
|:---------|:--------|:------------|
| DATABASE_URL | sqlite:///./incident_platform.db | Database connection string |
| LOG_LEVEL | INFO | Logging level |
| API_HOST | 0.0.0.0 | Backend API host |
| API_PORT | 8001 | Backend API port |
