# Vertru Document Extractor

A FastAPI-based document extraction service that uses Google's Gemini LLM to extract structured information from audit compliance documents. The service provides intelligent document analysis with confidence scoring for extracted data.

## Features

- **AI-Powered Extraction**: Uses Google's Gemini LLM via LangChain for intelligent document analysis
- **Multiple Format Support**: Supports PDF and text document processing
- **Confidence Scoring**: Provides reliability scores for extracted information
- **Asynchronous Processing**: Background task processing for large documents
- **RESTful API**: Clean API endpoints for document upload and result retrieval
- **Storage Management**: Secure file storage with SQLite database tracking

## Technology Stack

- **Backend**: FastAPI with Python 3.13+
- **AI/ML**: LangChain + Google Gemini LLM
- **Document Processing**: pdfplumber
- **Database**: SQLite with aiosqlite
- **Code Quality**: Ruff for linting and formatting

## Installation

### Prerequisites

- Python 3.13 or higher
- Google AI API key for Gemini access
- **Option 1**: [uv](https://docs.astral.sh/uv/) package manager (recommended)
- **Option 2**: pip and virtualenv (traditional method)

### Setup

1. **Clone the repository**:

   ```bash
   git clone <repository-url>
   cd vertru-task/vertru-be
   ```

2. Create and activate a Python virtual environment (Python 3.12+ required):

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. **Set up environment variables**:
   ```bash
   export GOOGLE_API_KEY="your-google-ai-api-key"
   export STORAGE_PATH_STR="storage/documents"  # Optional
   export MAX_FILE_SIZE="10485760"  # Optional (10MB default)
   ```

## Running the Application

### Local Development

```bash
fastapi dev api/main.py
```

### Using UV

- Install UV: https://docs.astral.sh/uv/

```bash
uv sync
uv run fastapi dev api/main.py
```

## API Documentation

Once the server is running, visit:

- **Interactive API Docs**: `http://localhost:8000/docs`

### API Endpoints

#### Upload and Process Document

```http
POST /api/v1/upload
Content-Type: multipart/form-data

file: <document-file>
```

**Response**: Returns a task ID for tracking processing status

#### Get Processing Results

```http
GET /api/v1/result/{task_id}
```

**Response**: Returns extracted information with confidence scores

## Project Structure

```
vertru-be/                     # Backend directory
├── api/                       # Main application package
│   ├── __init__.py
│   ├── main.py               # FastAPI application setup
│   ├── routers.py            # API route definitions
│   ├── extractor.py          # Document extraction logic
│   ├── llm.py                # LLM integration
│   └── db.py                 # Database operations
├── pyproject.toml            # Project dependencies (uv format)
├── uv.lock                   # Dependency lock file
├── requirements.txt          # Pip requirements (for compatibility)
├── ruff.toml                 # Ruff configuration
└── README.md                 # This file
```

## Frontend Integration

This backend is designed to work with the React frontend located in the `../vertru-fe/` directory. The API includes CORS configuration to allow requests from `http://localhost:5173` (the default Vite development server port).

To run the complete application:

1. Start the backend server (this directory)
2. Start the frontend development server (`../vertru-fe/`)

See the main project README in the root directory for complete setup instructions.

## Configuration

### Environment Variables

| Variable           | Description                         | Default             |
| ------------------ | ----------------------------------- | ------------------- |
| `GOOGLE_API_KEY`   | Google AI API key for Gemini access | Required            |
| `STORAGE_PATH_STR` | Directory for document storage      | `storage/documents` |
| `MAX_FILE_SIZE`    | Maximum upload file size in bytes   | `10485760` (10MB)   |

### Supported File Types

- PDF documents (`.pdf`)
- Plain text files (`.txt`)

## Error Handling

The API provides comprehensive error handling:

- **File validation**: Size and format checks
- **Processing errors**: Graceful degradation to pattern-based extraction
- **Rate limiting**: Built-in protection against abuse
- **Timeout handling**: Prevents hanging requests

## Troubleshooting

### Common Issues

1. **Module not found errors**:

   **With uv:**

   ```bash
   # Ensure you're in the correct directory and dependencies are installed
   cd vertru-be
   uv sync
   ```

   **With pip + virtualenv:**

   ```bash
   # Ensure you're in the correct directory and virtual environment is activated
   cd vertru-be
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Virtual environment not activated (pip users)**:

   ```bash
   # Check if virtual environment is activated (should see (.venv) in prompt)
   which python
   # Should point to .venv/bin/python

   # If not activated:
   source .venv/bin/activate  # On macOS/Linux

   ```

3. **Google API Key issues**:

   ```bash
   # Verify your API key is set correctly
   echo $GOOGLE_API_KEY
   # Or check if .env file exists and is properly formatted
   ```

4. **Port already in use**:

   ```bash
   # Kill process using port 8000
   lsof -ti:8000 | xargs kill -9
   # Or use a different port
   uvicorn api.main:app --port 8001
   ```

5. **CORS issues when testing with frontend**:

   - Ensure the frontend is running on `http://localhost:5173`
   - Check that CORS middleware is properly configured in `api/main.py`

6. **Database issues**:
   ```bash
   # Remove the database file to reset
   rm storage/images.db
   # The database will be recreated on next startup
   ```
