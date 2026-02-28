
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from auth import authenticate
from agents import research_agent

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/login")
def login(data: dict):
    authenticate(data["username"], data["password"])
    return {"status": "success"}

@app.post("/chat")
def chat(data: dict):
    answer = research_agent(data["message"])
    return {"response": answer}

@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    path = f"../uploads/{file.filename}"
    with open(path, "wb") as f:
        f.write(await file.read())
    return {"status": "uploaded"}
