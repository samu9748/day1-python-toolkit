import os
import shutil
from .config import MAX_UPLOAD_MB, ALLOWED_EXT


class UploadError(Exception):
    pass


def validate_and_save(src, dest_dir="uploads"):
    ext = src.rsplit(".", 1)[-1].lower()
    if ext not in ALLOWED_EXT:
        raise UploadError(f".{ext} allowed nahi. Allowed: {ALLOWED_EXT}")
    size_mb = os.path.getsize(src) / (1024 * 1024)
    if size_mb > MAX_UPLOAD_MB:
        raise UploadError(f"File {size_mb:.1f}MB, limit {MAX_UPLOAD_MB}MB")
    os.makedirs(dest_dir, exist_ok=True)
    return shutil.copy(src, dest_dir)