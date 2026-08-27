import sys
from pathlib import Path
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field

# Ensure shared directory is importable
SHARED_DIR = Path(__file__).resolve().parents[3] / "shared"
if str(SHARED_DIR) not in sys.path:
    sys.path.insert(0, str(SHARED_DIR))

from endpoints import UserRole


# Auth Schemas
class LoginRequest(BaseModel):
    email: str = Field(..., example="student@bmsce.ac.in")
    password: str = Field(..., example="password123")


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: str
    role: UserRole
    name: str


class UserProfile(BaseModel):
    id: str
    email: str
    name: str
    role: UserRole
    department: Optional[str] = "Computer Science & Engineering"


# Databricks Genie Schemas
class GenieQueryRequest(BaseModel):
    prompt: str = Field(..., example="Show top placement statistics by department")
    context_domain: Optional[str] = Field("GENERAL", example="PLACEMENT")
    filters: Optional[Dict[str, Any]] = None


class GenieQueryResponse(BaseModel):
    status: str = "success"
    query_id: str
    natural_answer: str
    sql_generated: Optional[str] = None
    structured_data: List[Dict[str, Any]] = []
    visualization_suggestion: Optional[str] = "BAR_CHART"


# Common API Response Wrapper
class GenericApiResponse(BaseModel):
    success: bool = True
    message: str
    data: Optional[Dict[str, Any]] = None
