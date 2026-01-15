from fastapi import FastAPI, Request, Response, HTTPException, UploadFile, File, APIRouter, Form
from fastapi.responses import JSONResponse, RedirectResponse, HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
import json
import requests
from typing import Optional, List
import os
import threading

app = FastAPI()

app.mount("/templates", StaticFiles(directory="templates"), name="templates")
app.mount("/styles", StaticFiles(directory="templates/styles"), name="styles")
app.mount("/js", StaticFiles(directory="templates/js"), name="js")

templates = Jinja2Templates(directory="templates")

@app.get("/")
def root():
    return JSONResponse(content={"message": "Frontend service is up!"}, status_code=200)

@app.get("/health")
def health():
    return JSONResponse(content={"status": "ok"}, status_code=200)

@app.get("/mainpage")
def mainpage(request: Request):
    return templates.TemplateResponse("mainpage.html", {"request": request})

class ReviewRequest(BaseModel):
    review: str = ""

@app.post("/classify_text")
def classify_endpoint(review_request: ReviewRequest):
    request_ = requests.post("http://model_service:8000/classify_text", json=review_request.dict())
    return request_.json()
