
from fastapi import HTTPException

USERNAME = "admin"
PASSWORD = "mahindra123"

def authenticate(username, password):
    if username == USERNAME and password == PASSWORD:
        return True
    raise HTTPException(status_code=401, detail="Invalid login")
