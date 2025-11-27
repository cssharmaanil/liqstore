import os
from pathlib import Path
from typing import Optional
import uuid

UPLOAD_DIR = os.getenv("UPLOAD_DIR", "uploads")
ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".webp"}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB

def ensure_upload_dir():
    """Ensure the upload directory exists."""
    Path(UPLOAD_DIR).mkdir(parents=True, exist_ok=True)

def is_allowed_file(filename: str) -> bool:
    """
    Check if file extension is allowed.
    
    Args:
        filename: Name of the file
    
    Returns:
        True if allowed, False otherwise
    """
    ext = Path(filename).suffix.lower()
    return ext in ALLOWED_EXTENSIONS

def save_uploaded_file(file_content: bytes, filename: str) -> Optional[str]:
    """
    Save an uploaded file.
    
    Args:
        file_content: File content as bytes
        filename: Original filename
    
    Returns:
        Saved file path or None if failed
    """
    if not is_allowed_file(filename):
        return None
    
    if len(file_content) > MAX_FILE_SIZE:
        return None
    
    ensure_upload_dir()
    
    # Generate unique filename
    ext = Path(filename).suffix
    unique_filename = f"{uuid.uuid4()}{ext}"
    file_path = Path(UPLOAD_DIR) / unique_filename
    
    try:
        with open(file_path, "wb") as f:
            f.write(file_content)
        return str(file_path)
    except Exception as e:
        print(f"Failed to save file: {str(e)}")
        return None

def delete_file(file_path: str) -> bool:
    """
    Delete a file.
    
    Args:
        file_path: Path to the file
    
    Returns:
        True if deleted, False otherwise
    """
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
            return True
        return False
    except Exception as e:
        print(f"Failed to delete file: {str(e)}")
        return False

def get_file_url(file_path: str) -> str:
    """
    Get URL for a file.
    
    Args:
        file_path: Path to the file
    
    Returns:
        URL string
    """
    if not file_path:
        return ""
    
    # In production, this would be a CDN URL
    base_url = os.getenv("FILE_BASE_URL", "/uploads")
    return f"{base_url}/{Path(file_path).name}"

