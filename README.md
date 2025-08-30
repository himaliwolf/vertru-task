# Vertru Task - Document Extraction Application

This project consists of a full-stack application for document extraction and analysis using AI-powered tools.

## Project Structure

The application is split into two main components:

### 🔧 Backend (`vertru-be/`)

- **FastAPI-based document extraction service**
- Uses Google's Gemini LLM for intelligent document analysis
- Provides RESTful API endpoints for document upload and processing
- Supports PDF and text document formats with confidence scoring

### 🎨 Frontend (`vertru-fe/`)

- **React + TypeScript + Vite application**
- Modern web interface for document upload and results visualization
- Responsive design with component-based architecture

## Getting Started

To run this application, you'll need to set up both the backend and frontend components:

### 1. Backend Setup

Navigate to the backend directory and follow the setup instructions:

```bash
cd vertru-be/
```

📖 **For detailed backend setup and running instructions, see: [`vertru-be/README.md`](./vertru-be/README.md)**

### 2. Frontend Setup

Navigate to the frontend directory and follow the setup instructions:

```bash
cd vertru-fe/
```

📖 **For detailed frontend setup and running instructions, see: [`vertru-fe/README.md`](./vertru-fe/README.md)**

## Quick Start Commands

After following the setup instructions in each README:

1. **Start the backend** (from `vertru-be/` directory):

   ```bash
   fastapi dev api/main.py
   ```

2. **Start the frontend** (from `vertru-fe/` directory):
   ```bash
   npm run dev
   ```

## Features

- 🤖 AI-powered document extraction using Google Gemini LLM
- 📄 Support for PDF and text document processing
- 🎯 Confidence scoring for extracted information
- ⚡ Asynchronous processing for large documents
- 🔄 Real-time updates and background task processing
- 🎨 Modern, responsive web interface

## Architecture

```
vertru-task/
├── vertru-be/          # Backend API service
│   ├── api/            # FastAPI application
│   ├── storage/        # Document storage and database
│   └── README.md       # Backend setup instructions
├── vertru-fe/          # Frontend React application
│   ├── src/            # React components and assets
│   └── README.md       # Frontend setup instructions
└── README.md           # This file
```
