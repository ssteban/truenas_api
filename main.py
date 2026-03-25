import os
from fastapi import FastAPI, UploadFile, File, HTTPException
from service.ftp_service import upload_to_ftp
from service.smb_service import upload_to_smb
from service.s3_service import upload_to_s3
from service.nfs_service import upload_to_nfs
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="TrueNAS File Upload API")

@app.post("/upload/ftp")
async def upload_ftp(file: UploadFile = File(...)):
    try:
        # Use a temporary file or read into memory
        # For simplicity, we read into memory. For large files, stream it.
        upload_to_ftp(file.file, file.filename)
        return {"message": f"File {file.filename} uploaded to FTP successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/upload/smb")
async def upload_smb(file: UploadFile = File(...)):
    try:
        upload_to_smb(file.file, file.filename)
        return {"message": f"File {file.filename} uploaded to SMB successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/upload/s3")
async def upload_s3(file: UploadFile = File(...)):
    try:
        upload_to_s3(file.file, file.filename)
        return {"message": f"File {file.filename} uploaded to S3 successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/upload/nfs")
async def upload_nfs(file: UploadFile = File(...)):
    try:
        upload_to_nfs(file.file, file.filename)
        return {"message": f"File {file.filename} uploaded to NFS successfully (Note: simulated/placeholder)"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)