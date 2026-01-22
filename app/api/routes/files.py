import os
from fastapi import APIRouter, Depends, UploadFile, File as FastAPIFile
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.file import File
from app.services.auth_dependency import get_current_user

from fastapi.responses import FileResponse
from fastapi import HTTPException

UPLOAD_DIR = os.getenv("UPLOAD_DIR", "uploads")

router = APIRouter(prefix="/files", tags=["Files"])

@router.post("/upload")
def upload_file(
    uploaded_file: UploadFile = FastAPIFile(...),
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    file_path = os.path.join(UPLOAD_DIR, uploaded_file.filename)

    with open(file_path, "wb") as f:
        f.write(uploaded_file.file.read())

    db_file = File(
        filename=uploaded_file.filename,
        filepath=file_path
    )

    db.add(db_file)
    db.commit()
    db.refresh(db_file)

    return {"filename": db_file.filename}

@router.get("/download/{file_id}")
def download_file(
    file_id: int,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    db_file = db.query(File).filter(File.id == file_id).first()

    if not db_file:
        raise HTTPException(status_code=404, detail="File not found")

    if not os.path.exists(db_file.filepath):
        raise HTTPException(status_code=404, detail="File missing on disk")

    return FileResponse(
        path=db_file.filepath,
        filename=db_file.filename,
        media_type="application/octet-stream"
    )

@router.delete("/delete/{file_id}")
def delete_file(
    file_id: int,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    db_file = db.query(File).filter(File.id == file_id).first()

    if not db_file:
        raise HTTPException(status_code=404, detail="File not found")

    if os.path.exists(db_file.filepath):
        os.remove(db_file.filepath)

    db.delete(db_file)
    db.commit()

    return {"detail": "File deleted successfully"}
