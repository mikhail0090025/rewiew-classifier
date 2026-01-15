from model_scr import get_prediction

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

@app.get("/")
def root():
    return JSONResponse(content={"message": "Model service is up!"}, status_code=200)

@app.get("/health")
def health():
    return JSONResponse(content={"status": "ok"}, status_code=200)

class ReviewRequest(BaseModel):
    review: str = ""

@app.post("/classify_text")
def classify_text_endpoint(review_request: ReviewRequest):
    prediction = get_prediction(review_request.review)
    return prediction