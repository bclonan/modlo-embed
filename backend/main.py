from fastapi import FastAPI, UploadFile
from fastapi.responses import FileResponse
import hashlib, os

app = FastAPI()
UPLOAD_DIR = "uploads"

@app.post("/upload")
async def upload(file: UploadFile):
    content = await file.read()
    file_hash = hashlib.sha256(content).hexdigest()[:32]
    path = f"{UPLOAD_DIR}/{file_hash}.bin"
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    with open(path, "wb") as f:
        f.write(content)
    return {"grid_id": file_hash}

@app.get("/file/{grid_id}")
def get_file(grid_id: str):
    path = f"{UPLOAD_DIR}/{grid_id}.bin"
    if os.path.exists(path):
        return FileResponse(path, filename=f"{grid_id}.bin", media_type="application/octet-stream")
    return {"error": "File not found"}