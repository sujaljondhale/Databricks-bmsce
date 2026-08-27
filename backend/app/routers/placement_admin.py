import sys
from pathlib import Path
from typing import Dict, Any
from fastapi import APIRouter
from app.schemas.common import GenericApiResponse

SHARED_DIR = Path(__file__).resolve().parents[3] / "shared"
if str(SHARED_DIR) not in sys.path:
    sys.path.insert(0, str(SHARED_DIR))

from endpoints import Endpoints

router = APIRouter(tags=["Placement Teams & Admin Offices"])


# Placement APIs
@router.get(Endpoints.PLACEMENT_STUDENT_PERFORMANCE)
async def get_placement_student_performance():
    return GenericApiResponse(
        message="Fetched placement candidate performance metrics",
        data={
            "eligible_students": 450,
            "tier1_ready": 180,
            "skill_breakdown": {"DSA": "High", "System Design": "Medium", "Cloud": "High"}
        }
    )


@router.get(Endpoints.PLACEMENT_PARTNERED_COMPANIES)
async def get_partnered_companies():
    return GenericApiResponse(
        message="Fetched recruiting company partners",
        data={
            "companies": [
                {"name": "Databricks", "drives_scheduled": 2, "avg_package_lpa": 24.0},
                {"name": "Google", "drives_scheduled": 1, "avg_package_lpa": 32.0},
                {"name": "Microsoft", "drives_scheduled": 1, "avg_package_lpa": 28.0}
            ]
        }
    )


@router.get(Endpoints.PLACEMENT_CALENDAR)
async def get_placement_calendar():
    return GenericApiResponse(
        message="Fetched placement calendar and drive schedule",
        data={
            "upcoming_drives": [
                {"company": "Databricks", "date": "2026-09-10", "type": "ON_CAMPUS"},
                {"company": "Atlassian", "date": "2026-09-18", "type": "VIRTUAL"}
            ]
        }
    )


@router.get(Endpoints.PLACEMENT_READINESS_PREDICTOR)
async def get_placement_readiness_predictor():
    return GenericApiResponse(
        message="Fetched Genie AI placement readiness prediction",
        data={
            "readiness_score": 87.5,
            "strength_areas": ["Problem Solving", "Databricks SQL"],
            "recommended_focus": ["Mock System Design Interviews"]
        }
    )


@router.post(Endpoints.PLACEMENT_INTERVENTION_OPTIMIZER)
async def run_placement_intervention_optimizer(payload: Dict[str, Any]):
    return GenericApiResponse(
        message="Generated targeted training interventions for at-risk candidates",
        data={
            "students_targeted": 35,
            "recommended_bootcamp": "Advanced Algorithms & Data Engineering Intensive"
        }
    )


@router.get(Endpoints.PLACEMENT_RECRUITER_DEMAND_RADAR)
async def get_recruiter_demand_radar():
    return GenericApiResponse(
        message="Fetched industry recruiter demand trends",
        data={
            "top_demanded_skills": [
                {"skill": "Databricks & Delta Lake", "growth": "+42%"},
                {"skill": "LLM Fine-tuning & RAG", "growth": "+38%"},
                {"skill": "PySpark Distributed Computing", "growth": "+29%"}
            ]
        }
    )


# Admin APIs
@router.post(Endpoints.ADMIN_FEES_MANAGEMENT)
async def manage_fees_structure(payload: Dict[str, Any]):
    return GenericApiResponse(
        message="Updated campus fee structures",
        data={"action": "STRUCTURE_UPDATED", "status": "ACTIVE"}
    )


@router.post(Endpoints.ADMIN_ADMISSIONS)
async def process_admissions(payload: Dict[str, Any]):
    return GenericApiResponse(
        message="Processed student admission registration",
        data={"registration_status": "CONFIRMED", "student_id": "BMS2026_0912"}
    )


@router.get(Endpoints.ADMIN_BANK_STATEMENTS)
async def get_bank_statements_analysis():
    return GenericApiResponse(
        message="Fetched automated bank statement reconciliation",
        data={
            "reconciled_transactions": 1420,
            "unmatched_count": 2,
            "audit_status": "CLEAN"
        }
    )


@router.post(Endpoints.ADMIN_TRANSPORT_ALLOCATION)
async def allocate_transport(payload: Dict[str, Any]):
    return GenericApiResponse(
        message="Updated campus transport bus allocation",
        data={"routes_optimized": 14, "total_buses": 28, "capacity_utilization": "91%"}
    )
