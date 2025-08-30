import logging
from typing import Dict, Any

import pdfplumber
from pathlib import Path

from .llm import extract_with_llm
from .db import add_result


# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def _extract_text_from_file(file_path: Path) -> str:
    """Extract text from a file based on its extension."""
    file_extension = file_path.suffix.lower()

    if file_extension == ".pdf":
        return _extract_text_from_pdf(file_path)
    elif file_extension == ".txt":
        text = _extract_text_from_txt(file_path)
        return text if text is not None else ""
    else:
        raise ValueError(
            f"Unsupported file type: {file_extension}. Only PDF and TXT files are supported."
        )


def _extract_text_from_pdf(file_path: Path) -> str:
    """Extract text from PDF file."""
    text = ""
    try:
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        logger.warning(f"pdfplumber failed for {file_path}: {e}")

    return text.strip()


def _extract_text_from_txt(file_path: Path) -> str | None:
    """Extract text from TXT file."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()
    except Exception as e:
        logger.error(f"Failed to read {file_path}: {e}")


async def extract_from_file(file_path: Path, task_id: str) -> Dict[str, Any]:
    """Extract information from a document file using LLM."""
    try:
        # Extract text from file
        text = _extract_text_from_file(file_path)
        if not text.strip():
            raise Exception("No text were read from the document")

        # Use LLM extraction if available, otherwise fall back to pattern-based
        result: Dict[str, Any] = await extract_with_llm(text=text)

        await add_result(task_id=task_id, result=result)
        return result

    except Exception as e:
        logger.error(f"Error extracting from {file_path}: {e}")
        from .db import mark_failed

        await mark_failed(task_id)
        raise
