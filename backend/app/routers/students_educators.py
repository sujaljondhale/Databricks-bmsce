import sys
from pathlib import Path
from typing import Dict, Any
from fastapi import APIRouter
from app.schemas.common import GenericApiResponse

SHARED_DIR = Path(__file__).resolve().parents[3] / "shared"
if str(SHARED_DIR) not in sys.path:
    sys.path.insert(0, str(SHARED_DIR))

from endpoints import Endpoints

router = APIRouter(tags=["Students & Educators — HOD Dept"])


# Student APIs
@router.get(Endpoints.STUDENTS_ATTENDANCE)
async def get_student_attendance():
    return GenericApiResponse(
        message="Fetched student attendance report",
        data={
            "overall_percentage": 88.5,
            "subject_breakdown": [
                {"code": "CS601", "name": "Cloud Computing & Databricks", "percentage": 92.0},
                {"code": "CS602", "name": "Machine Learning", "percentage": 85.0},
                {"code": "CS603", "name": "Database Internals", "percentage": 88.5}
            ]
        }
    )


@router.get(Endpoints.STUDENTS_ANNOUNCEMENTS)
async def get_student_announcements():
    return GenericApiResponse(
        message="Fetched student announcements",
        data={
            "announcements": [
                {"id": 1, "title": "Databricks Hackathon Submissions Open", "date": "2026-08-27", "priority": "URGENT"},
                {"id": 2, "title": "Placement Orientation for 7th Sem", "date": "2026-08-29", "priority": "HIGH"}
            ]
        }
    )


@router.get(Endpoints.STUDENTS_FEES)
async def get_student_fees():
    return GenericApiResponse(
        message="Fetched student fee status",
        data={
            "total_fee": 125000,
            "paid_amount": 125000,
            "due_amount": 0,
            "status": "PAID"
        }
    )


@router.get(Endpoints.STUDENTS_ASSIGNMENTS)
async def get_student_assignments():
    return GenericApiResponse(
        message="Fetched assignments list",
        data={
            "assignments": [
                {"title": "Genie Agent Data Modeling", "due_date": "2026-09-02", "status": "SUBMITTED"},
                {"title": "PySpark Delta Lake Pipeline", "due_date": "2026-09-10", "status": "PENDING"}
            ]
        }
    )


@router.get(Endpoints.STUDENTS_RESULTS)
async def get_student_results():
    return GenericApiResponse(
        message="Fetched student exam results",
        data={
            "cgpa": 9.24,
            "sgpa_current": 9.40,
            "credits_earned": 142
        }
    )


# Educator APIs
@router.get(Endpoints.EDUCATORS_WORKLOAD)
async def get_educator_workload():
    return GenericApiResponse(
        message="Fetched faculty workload analysis",
        data={
            "teaching_hours_per_week": 16,
            "lab_sessions": 4,
            "mentored_projects": 6,
            "workload_status": "BALANCED"
        }
    )


@router.get(Endpoints.EDUCATORS_TIMETABLE)
async def get_educator_timetable():
    return GenericApiResponse(
        message="Fetched weekly class timetable",
        data={
            "schedule": [
                {"day": "Monday", "time": "09:00 - 10:00", "subject": "CS601 Cloud Computing", "room": "LH-201"},
                {"day": "Wednesday", "time": "11:00 - 13:00", "subject": "CS601 Lab", "room": "Lab-3"}
            ]
        }
    )


@router.get(Endpoints.EDUCATORS_COLLABORATION_FINDER)
async def get_educator_collaboration_finder():
    return GenericApiResponse(
        message="Fetched potential research collaboration faculty",
        data={
            "suggested_collaborators": [
                {"name": "Dr. ECE Specialist", "dept": "ECE", "overlapping_domain": "IoT Analytics"},
                {"name": "Prof. Data Science", "dept": "ISE", "overlapping_domain": "GenAI Systems"}
            ]
        }
    )


@router.post(Endpoints.EDUCATORS_ASSESSMENTS)
async def submit_educator_assessments(payload: Dict[str, Any]):
    return GenericApiResponse(
        message="Assessments and grades successfully recorded",
        data={"records_processed": 60, "submitted_by": "Prof. Educator"}
    )
