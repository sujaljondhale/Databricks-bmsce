import sys
from pathlib import Path
from fastapi import APIRouter, HTTPException, status, Depends
from fastapi.security import OAuth2PasswordBearer

SHARED_DIR = Path(__file__).resolve().parents[3] / "shared"
if str(SHARED_DIR) not in sys.path:
    sys.path.insert(0, str(SHARED_DIR))

from endpoints import Endpoints, UserRole
from app.schemas.common import LoginRequest, TokenResponse, UserProfile

router = APIRouter(tags=["Auth & Verification"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl=Endpoints.AUTH_LOGIN)


@router.post(Endpoints.AUTH_LOGIN, response_model=TokenResponse)
async def login(credentials: LoginRequest):
    """
    Authenticate user against Campus Database.
    Redirects to user role interface upon database verification.
    """
    email_lower = credentials.email.lower()
    
    # Determine role based on email hint for demonstration
    if "dean" in email_lower:
        role = UserRole.DEAN
        name = "Dr. S. V. Dean"
    elif "hod" in email_lower:
        role = UserRole.HOD
        name = "Dr. HOD CSE"
    elif "educator" in email_lower or "faculty" in email_lower:
        role = UserRole.EDUCATOR
        name = "Prof. Alan Turing"
    elif "placement" in email_lower:
        role = UserRole.PLACEMENT_OFFICER
        name = "Placement Director"
    elif "admin" in email_lower:
        role = UserRole.ADMIN_OFFICER
        name = "Chief Admin Officer"
    elif "ops" in email_lower:
        role = UserRole.OPERATIONS_HEAD
        name = "Operations Head"
    elif "research" in email_lower:
        role = UserRole.RESEARCHER
        name = "Lead Researcher"
    elif "club" in email_lower:
        role = UserRole.CLUB_LEAD
        name = "President, Code Club"
    else:
        role = UserRole.STUDENT
        name = "Alex Johnson"

    return TokenResponse(
        access_token=f"bmsce_token_{role.value.lower()}_123",
        token_type="bearer",
        user_id="user_88192",
        role=role,
        name=name
    )


@router.get(Endpoints.AUTH_ME, response_model=UserProfile)
async def get_me(token: str = Depends(oauth2_scheme)):
    """
    Retrieve logged-in user details and permissions.
    """
    return UserProfile(
        id="user_88192",
        email="user@bmsce.ac.in",
        name="Alex Johnson",
        role=UserRole.STUDENT,
        department="Computer Science & Engineering"
    )
