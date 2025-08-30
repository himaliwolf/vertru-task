import json
import os
import uuid
from http import HTTPStatus
from pathlib import Path
from typing import Dict, Any

from fastapi import APIRouter, File, HTTPException, UploadFile, BackgroundTasks
from fastapi.responses import JSONResponse

from .extractor import extract_from_file
from .db import add_task, fetch_task_result


router = APIRouter()

# Create storage directory if it doesn't exist
STORAGE_PATH_STR = os.getenv("STORAGE_PATH_STR", "storage/documents")
STORAGE_DIR = Path(STORAGE_PATH_STR)
STORAGE_DIR.mkdir(parents=True, exist_ok=True)

# Allowed file extensions for upload
ALLOWED_EXTENSIONS = {".pdf", ".txt"}

# Maximum file size (2MB)
MAX_FILE_SIZE = int(os.getenv("MAX_FILE_SIZE", 10 * 1024 * 1024))


def _validate_file(file: UploadFile, content: bytes) -> None:
    """Check if the file has a valid extension and size."""
    ext = Path(file.filename).suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        print(f"Invalid file extension: {file.filename}")
        raise HTTPException(
            status_code=HTTPStatus.BAD_REQUEST,
            detail=f"Invalid file type. Allowed extensions: {ALLOWED_EXTENSIONS}.",
        )
    if len(content) > MAX_FILE_SIZE:
        print(f"File too large: {file.filename} ({len(content)} bytes)")
        raise HTTPException(
            status_code=HTTPStatus.BAD_REQUEST,
            detail=f"File too large. Maximum size is {MAX_FILE_SIZE // (1024 * 1024)}MB.",
        )


def _generate_unique_id() -> str:
    """Generate a unique identifier for the file."""
    return str(uuid.uuid4())


def _get_file_path(document_id: str, original_filename: str) -> Path:
    """Get the storage file path for a document."""
    extension = Path(original_filename).suffix.lower()
    return STORAGE_DIR / f"{document_id}{extension}"


@router.post("/extract")
async def extract(background_tasks: BackgroundTasks, file: UploadFile = File(...)):
    """Upload a .pdf or.txt file and return a unique identifier."""
    content = await file.read()
    _validate_file(file, content)
    task_id = _generate_unique_id()
    file_path = _get_file_path(task_id, file.filename)
    try:
        with open(file_path, "wb") as buffer:
            buffer.write(content)
            background_tasks.add_task(extract_from_file, file_path, task_id)
            await add_task(task_id=task_id)

        return JSONResponse(
            status_code=HTTPStatus.ACCEPTED,
            content={"task_id": task_id, "message": "Extraction process started"},
        )

    except Exception as e:
        print(f"Error saving file: {e}")
        if file_path.exists():
            file_path.unlink()
        raise HTTPException(
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
            detail=f"Failed to save file: {str(e)}",
        )


@router.get("/results/{task_id}")
async def result(task_id: str) -> Dict[str, Any]:
    """Extract key information from an uploaded document."""
    try:
        task_result_data = await fetch_task_result(task_id=task_id)

        # Check if task exists
        if not task_result_data:
            raise HTTPException(
                status_code=HTTPStatus.NOT_FOUND,
                detail=f"Task with ID {task_id} not found",
            )

        task_status = task_result_data["status"]

        if task_status == "STARTED":
            return JSONResponse(
                status_code=HTTPStatus.ACCEPTED,
                content={
                    "task_id": task_id,
                    "status": "processing",
                    "message": "Task is still being processed. Please check back later.",
                },
            )

        elif task_status == "FAILED":
            return JSONResponse(
                status_code=HTTPStatus.UNPROCESSABLE_ENTITY,
                content={
                    "task_id": task_id,
                    "status": "failed",
                    "message": "Task processing failed",
                },
            )

        elif task_status == "SUCCEEDED":
            # Parse the JSON result if it exists
            result_data = None
            if task_result_data["result"]:
                try:
                    result_data = json.loads(task_result_data["result"])
                except json.JSONDecodeError:
                    # If it's not valid JSON, treat as string
                    result_data = task_result_data["result"]

            return JSONResponse(
                status_code=HTTPStatus.OK,
                content=result_data,
            )

        else:
            # Unknown status
            return JSONResponse(
                status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
                content={
                    "task_id": task_id,
                    "status": "unknown",
                    "message": f"Unknown task status: {task_status}",
                },
            )

    except HTTPException:
        raise
    except Exception as e:
        print(f"Error retrieving result for task {task_id}: {e}")
        raise HTTPException(
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve task result: {str(e)}",
        )
