# Company GPT Chart Data Server

A Tornado-based web server that provides intelligent chart visualizations and conversational analytics by integrating with the Northwind AI Backend microservice. This service handles user interactions, chat interfaces, and data visualizations while delegating natural language processing and SQL generation to the backend.

## Purpose

This frontend service provides a user-friendly interface for business intelligence queries. Users can ask natural language questions about business data, and the service coordinates with the Northwind AI Backend to generate SQL queries, retrieve data, and present interactive visualizations.

## Architecture

```
┌─────────────────────┐    HTTP POST    ┌─────────────────────┐
│  Company GPT Chart  │    /query-with- │   Northwind AI      │
│  Data Server        │ ──► viz          │   Backend           │
│  (Tornado)          │                  │   (FastAPI)         │
│  Port: 8890         │                  │   Port: 8000        │
└─────────────────────┘                  └─────────────────────┘
           │                                        │
           │ User Interface                         │ Database Queries
           │ Chat & Charts                          ▼
           ▼                              ┌─────────────────────┐
    ┌──────────────┐                      │   Azure SQL Server  │
    │    Users     │                      │   Northwind DB      │
    │   (Web UI)   │                      └─────────────────────┘
    └──────────────┘
```

## Features

### Core Functionality
- **Chat Interface**: Conversational UI for natural language queries
- **Chart Rendering**: Dynamic visualization of query results
- **Session Management**: User session tracking and conversation history
- **Real-time Updates**: Asynchronous data loading and chart updates
- **Microservice Integration**: Seamless communication with AI backend

### Technical Features
- **Tornado Web Framework**: High-performance async web server
- **RESTful API**: HTTP endpoints for frontend integration
- **WebSocket Support**: Real-time communication capabilities
- **CORS Enabled**: Cross-origin requests for frontend frameworks
- **Health Monitoring**: Service status and dependency checks

## Prerequisites

- **Python 3.10+**
- **Tornado framework**
- **Northwind AI Backend** running on http://localhost:8000
- **Modern web browser** for the user interface

## Quick Start

### 1. Environment Setup

Create a `.env` file in the root directory:

```env
# OpenAI Configuration (if needed for local processing)
openAiApiKey=your_openai_api_key_here

# Backend Service Configuration
NORTHWIND_BACKEND_URL=http://localhost:8000

# Server Configuration
SERVER_PORT=8890
DEBUG_MODE=true
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Start the Northwind AI Backend

Ensure the backend is running first:
```bash
# In the northwind-ai-backend directory
cd app
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 4. Start the Chart Data Server

```bash
python main.py
```

### 5. Verify Setup

```bash
# Check chart server health
curl http://localhost:8890/test

# Test chart data endpoint
curl -X POST "http://localhost:8890/sampleChartDataHandler" \
     -H "Content-Type: application/json" \
     -d '{"userPrompt": "Show me top customers", "userChatID": "test123"}'
```

## API Endpoints

### Main Endpoints

| Endpoint | Method | Description |
|----------|---------|-------------|
| `/test` | GET | Service health check |
| `/sampleChartDataHandler` | POST | Main chart data processing endpoint |
| `/health` | GET | Detailed health status including backend connectivity |

### Request Format

```json
{
  "userPrompt": "What are the top selling products?",
  "userChatID": "user_session_123"
}
```

### Response Format

```json
{
  "success": true,
  "data": [
    {"ProductName": "Chai", "TotalSales": 15000},
    {"ProductName": "Chang", "TotalSales": 12000}
  ],
  "chartConfig": {
    "type": "bar",
    "xKey": "ProductName",
    "yKey": "TotalSales"
  },
  "summary": "Top selling products analysis...",
  "sql": "SELECT TOP 10 ProductName, SUM(TotalSales)...",
  "sessionId": "user_session_123"
}
```

## Integration with Northwind AI Backend

The chart server acts as a frontend microservice that delegates complex data processing to the AI backend:

### Data Flow

1. **User Input**: User asks natural language question through web interface
2. **Request Processing**: Chart server receives user prompt and session ID
3. **Backend Call**: Server forwards request to Northwind AI Backend via HTTP POST
4. **AI Processing**: Backend uses OpenAI to generate SQL and query database
5. **Data Return**: Backend returns structured data and visualization suggestions
6. **Chart Rendering**: Chart server processes data for visualization libraries
7. **User Response**: Interactive charts and analysis presented to user

### Backend Integration Code

```python
# Main integration handler
import requests

backend_url = "http://localhost:8000"
api_response = requests.post(
    f"{backend_url}/query-with-viz", 
    json={"question": userPrompt, "session_id": userChatID}, 
    timeout=30
)

if api_response.status_code == 200:
    data = api_response.json()
    return {
        "success": True,
        "data": data["data"],
        "chartConfig": data["chart_config"],
        "summary": data["summary"],
        "sql": data["sql"]
    }
```

## Service Dependencies

### Required Services
- **Northwind AI Backend**: Must be running on port 8000
- **Azure SQL Server**: Database connectivity through backend
- **OpenAI API**: Natural language processing through backend

### Optional Services
- **Load Balancer**: For production deployment
- **Reverse Proxy**: SSL termination and routing
- **Monitoring**: Health check aggregation

## Development

### Project Structure

```
companyGptChartDataSrvr/
├── main.py                    # Main Tornado application
├── requirements.txt           # Python dependencies
├── .env                       # Environment configuration
├── static/                    # Static web assets (if any)
├── templates/                 # HTML templates (if any)
└── README.md                  # This file
```

### Key Components

1. **Request Handler**: Processes user prompts and manages sessions
2. **Backend Client**: HTTP client for communicating with AI backend
3. **Chart Processor**: Formats data for visualization libraries
4. **Session Manager**: Tracks user conversations and context

### Adding New Features

- **New chart types**: Update chart processing logic
- **UI enhancements**: Modify templates and static assets
- **Additional backends**: Add new microservice integrations
- **Authentication**: Implement user management system

## Configuration

### Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `openAiApiKey` | OpenAI API key (backup) | `sk-proj-...` |
| `NORTHWIND_BACKEND_URL` | Backend service URL | `http://localhost:8000` |
| `SERVER_PORT` | Chart server port | `8890` |
| `DEBUG_MODE` | Enable debug logging | `true` |

### Tornado Configuration

```python
app_settings = {
    'debug': os.getenv('DEBUG_MODE', 'false').lower() == 'true',
    'autoreload': True,
    'serve_traceback': True
}
```

## Deployment

### Development Deployment

```bash
# Start backend first
cd ../northwind-ai-backend/app
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Start chart server
python main.py
```

### Production Deployment

```bash
# Start backend service
systemctl start northwind-backend

# Start chart server with production settings
DEBUG_MODE=false python main.py
```

### Docker Deployment

```bash
# Build image
docker build -t company-chart-server .

# Run container
docker run -d \
  --env-file .env \
  -p 8890:8890 \
  --name chart-server \
  company-chart-server
```

### Health Monitoring

Monitor both services:
```bash
# Chart server health
curl http://localhost:8890/test

# Backend connectivity
curl http://localhost:8000/health
```

## Example Usage

### Basic Chart Request
```bash
curl -X POST "http://localhost:8890/sampleChartDataHandler" \
     -H "Content-Type: application/json" \
     -d '{
       "userPrompt": "Show me sales by country", 
       "userChatID": "demo_user"
     }'
```

### Session-based Request
```bash
curl -X POST "http://localhost:8890/sampleChartDataHandler" \
     -H "Content-Type: application/json" \
     -d '{
       "userPrompt": "Now show me the monthly trends", 
       "userChatID": "demo_user"
     }'
```

## Integration Notes

This service is designed to work specifically with:
- **Northwind AI Backend** (primary data source)
- **Modern web frontends** (React, Vue, Angular)
- **Business intelligence dashboards**
- **Chat-based interfaces**

The microservice architecture allows for independent scaling and development while maintaining clear separation of concerns between UI and data processing layers.