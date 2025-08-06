"""
Rantilini Portfolio Website Backend
A sophisticated portfolio website with filtering and NDA-gated content
"""

from fastapi import FastAPI, HTTPException, Depends, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import json
import hashlib
import secrets
import time
from datetime import datetime, timedelta
import os

app = FastAPI(title="Rantilini Portfolio API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage for demonstration (in production, use a proper database)
nda_codes = {
    # Example hashed codes - in production, generate and store securely
    hashlib.sha256("DEMO2024".encode()).hexdigest(): {"valid": True, "expires": None},
    hashlib.sha256("TEST1234".encode()).hexdigest(): {"valid": True, "expires": None},
}

# Rate limiting storage
rate_limit_attempts = {}

class NDAuthRequest(BaseModel):
    code: str

class EntryResponse(BaseModel):
    id: str
    title: str
    brief: str
    date_start: str
    date_end: Optional[str]
    disciplines: List[str]
    industries: List[str]
    affiliate_institutions: List[str]
    thumbnail: str
    nda_required: bool
    links: dict
    skills: List[str]
    priority: int

# Load portfolio data
def load_portfolio_data():
    try:
        with open('data/portfolio_entries.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

@app.get("/")
async def read_root():
    return FileResponse('index.html')

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.post("/api/auth/nda")
async def authenticate_nda(request: NDAuthRequest, req: Request):
    # Rate limiting
    client_ip = req.client.host
    current_time = time.time()
    
    if client_ip in rate_limit_attempts:
        attempts = rate_limit_attempts[client_ip]
        # Remove old attempts (older than 1 hour)
        attempts = [t for t in attempts if current_time - t < 3600]
        if len(attempts) >= 5:  # Max 5 attempts per hour
            raise HTTPException(status_code=429, detail="Too many attempts. Please try again later.")
        attempts.append(current_time)
        rate_limit_attempts[client_ip] = attempts
    else:
        rate_limit_attempts[client_ip] = [current_time]
    
    # Hash the provided code
    code_hash = hashlib.sha256(request.code.encode()).hexdigest()
    
    # Check if code exists and is valid
    if code_hash in nda_codes and nda_codes[code_hash]["valid"]:
        # Generate session token
        session_token = secrets.token_urlsafe(32)
        return {
            "valid": True,
            "session_token": session_token,
            "message": "NDA code validated successfully"
        }
    else:
        raise HTTPException(status_code=401, detail="Invalid NDA code")

@app.get("/api/entries")
async def get_entries(
    disciplines: Optional[str] = None,
    industries: Optional[str] = None,
    nda_authenticated: bool = False
):
    entries = load_portfolio_data()
    
    # Parse filter parameters
    discipline_filter = disciplines.split(',') if disciplines else []
    industry_filter = industries.split(',') if industries else []
    
    # Filter entries
    filtered_entries = []
    for entry in entries:
        # Check discipline filter
        if discipline_filter and not any(d in entry.get('disciplines', []) for d in discipline_filter):
            continue
            
        # Check industry filter
        if industry_filter and not any(i in entry.get('industries', []) for i in industry_filter):
            continue
            
        # Handle NDA content
        entry_copy = entry.copy()
        if entry.get('nda_required', False) and not nda_authenticated:
            # Blur NDA content for unauthenticated users
            entry_copy['brief'] = "NDA required to view this work experience."
            entry_copy['thumbnail'] = entry_copy.get('thumbnail', '').replace('.jpg', '_blurred.jpg')
        
        filtered_entries.append(entry_copy)
    
    # Sort by priority and date
    filtered_entries.sort(key=lambda x: (
        -sum(1 for d in discipline_filter if d in x.get('disciplines', [])),
        -sum(1 for i in industry_filter if i in x.get('industries', [])),
        -x.get('priority', 0),
        -int(x.get('date_start', '2000').replace('-', ''))
    ))
    
    return {"entries": filtered_entries, "count": len(filtered_entries)}

@app.get("/api/entries/{entry_id}")
async def get_entry_detail(entry_id: str, nda_authenticated: bool = False):
    entries = load_portfolio_data()
    
    entry = next((e for e in entries if e['id'] == entry_id), None)
    if not entry:
        raise HTTPException(status_code=404, detail="Entry not found")
    
    if entry.get('nda_required', False) and not nda_authenticated:
        raise HTTPException(status_code=401, detail="NDA authentication required")
    
    return entry

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")
app.mount("/", StaticFiles(directory=".", html=True), name="root")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
