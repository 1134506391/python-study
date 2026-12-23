from fastapi import APIRouter, UploadFile
import os
import shutil

router = APIRouter()

@router.post("/uploadfile/")
async def create_upload_file(file: UploadFile):
        # 将上传的文件保存到指定路径
    with open(f"uploads/{file.filename}", "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    # UploadFile 提供的属性和方法
    return {
        "filename": file.filename,          # 文件名
        "content_type": file.content_type,  # 文件 MIME 类型
        "size": file.size,                  # 文件大小（字节）
    }

@router.post("/uploadfiles/")
async def create_upload_files(files: list[UploadFile]):
    os.makedirs("uploads", exist_ok=True)
    filenames = []
    for file in files:
        with open(f"uploads/{file.filename}", "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        filenames.append(file.filename)
    return {"filenames": filenames}