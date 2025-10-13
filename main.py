from fastapi import FastAPI, File, UploadFile, Form, Request
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.templating import Jinja2Templates
import os
import shutil
from trimmer import trim_video

app = FastAPI()
templates = Jinja2Templates(directory="templates")

UPLOAD_DIR = "uploads"
OUTPUT_DIR = "trimmed"
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

@app.get("/", response_class=HTMLResponse)
async def read_form(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/trim")
async def trim(
    request: Request,
    file: UploadFile = File(...),
    start_time: str = Form(...),  # e.g., "00:00:10"
    end_time: str = Form(...)      # e.g., "00:00:30"
):
    input_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(input_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    output_filename = f"trimmed_{file.filename}"
    output_path = os.path.join(OUTPUT_DIR, output_filename)

    result = trim_video(input_path, output_path, start_time, end_time)

    if result:
        return FileResponse(result, filename=output_filename, media_type="video/mp4")
    else:
        return {"error": "Video trimming failed"}
