"""
FastAPI Backend for Text2SQL
"""

from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
import secrets

from config import USERS, ALLOWED_ORIGINS, API_HOST, API_PORT
from database import (
    get_available_tables,
    get_table_schema,
    get_all_schemas,
    execute_query,
    validate_query
)
from llm import generate_sql

# Initialize FastAPI
app = FastAPI(
    title="Text2SQL API",
    description="Natural Language to SQL Query Generator",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

security = HTTPBasic()

# Pydantic Models
class LoginRequest(BaseModel):
    username: str
    password: str

class LoginResponse(BaseModel):
    success: bool
    message: str
    team: Optional[str] = None
    database: Optional[str] = None

class GenerateSQLRequest(BaseModel):
    question: str
    model: str = "perplexity"

class ExecuteQueryRequest(BaseModel):
    query: str

# Authentication
def get_current_user(credentials: HTTPBasicCredentials = Depends(security)) -> Dict[str, Any]:
    """Validate user credentials"""
    username = credentials.username
    password = credentials.password
    
    if username not in USERS:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Basic"},
        )
    
    user = USERS[username]
    
    if not secrets.compare_digest(password, user['password']):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Basic"},
        )
    
    return user

# Endpoints
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Text2SQL API",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/health")
async def health_check():
    """Health check"""
    return {"status": "healthy"}

@app.post("/api/login", response_model=LoginResponse)
async def login(request: LoginRequest):
    """Login endpoint"""
    try:
        username = request.username
        password = request.password
        
        if username not in USERS:
            return LoginResponse(
                success=False,
                message="Invalid credentials"
            )
        
        user = USERS[username]
        
        if password != user['password']:
            return LoginResponse(
                success=False,
                message="Invalid credentials"
            )
        
        return LoginResponse(
            success=True,
            message="Login successful",
            team=user['team'],
            database=user['database']
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/tables")
async def get_tables(current_user: Dict[str, Any] = Depends(get_current_user)):
    """Get available tables"""
    try:
        database = current_user['database']
        tables = get_available_tables(database)
        
        return {
            'success': True,
            'tables': tables
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/schema/{table_name}")
async def get_schema(
    table_name: str,
    current_user: Dict[str, Any] = Depends(get_current_user)
):
    """Get table schema"""
    try:
        database = current_user['database']
        schema = get_table_schema(database, table_name)
        
        return {
            'success': True,
            'schema': schema
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/schemas")
async def get_schemas(current_user: Dict[str, Any] = Depends(get_current_user)):
    """Get all table schemas"""
    try:
        database = current_user['database']
        schemas = get_all_schemas(database)
        
        return {
            'success': True,
            'schemas': schemas
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/generate-sql")
async def generate_sql_query(
    request: GenerateSQLRequest,
    current_user: Dict[str, Any] = Depends(get_current_user)
):
    """Generate SQL from natural language"""
    try:
        database = current_user['database']
        schemas = get_all_schemas(database)
        
        result = generate_sql(
            question=request.question,
            database=database,
            schemas=schemas,
            model=request.model
        )
        
        if result['success']:
            return {
                'success': True,
                'sql': result['sql'],
                'model': result['model']
            }
        else:
            return {
                'success': False,
                'error': result['error']
            }
        
    except Exception as e:
        return {
            'success': False,
            'error': str(e)
        }

@app.post("/api/execute")
async def execute_sql_query(
    request: ExecuteQueryRequest,
    current_user: Dict[str, Any] = Depends(get_current_user)
):
    """Execute SQL query"""
    try:
        # Validate query
        validation = validate_query(request.query)
        if not validation['valid']:
            return {
                'success': False,
                'error': validation['error']
            }
        
        database = current_user['database']
        result = execute_query(database, request.query)
        
        return result
        
    except Exception as e:
        return {
            'success': False,
            'error': str(e)
        }

# Run server
if __name__ == "__main__":
    import uvicorn
    
    print("="*60)
    print("Text2SQL API Server")
    print("="*60)
    print(f"Host: {API_HOST}")
    print(f"Port: {API_PORT}")
    print(f"Docs: http://localhost:{API_PORT}/docs")
    print("="*60)
    
    uvicorn.run(
        "main:app",
        host=API_HOST,
        port=API_PORT,
        reload=True
    )
