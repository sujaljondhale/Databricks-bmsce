import sys
from pathlib import Path
from typing import Dict, Any
from fastapi import APIRouter
from app.schemas.common import GenericApiResponse

SHARED_DIR = Path(__file__).resolve().parents[3] / "shared"
if str(SHARED_DIR) not in sys.path:
    sys.path.insert(0, str(SHARED_DIR))

from endpoints import Endpoints

router = APIRouter(tags=["Dean Dashboard"])


@router.get(Endpoints.DEAN_CALENDAR_EVENTS)
async def get_dean_calendar_events():
    return GenericApiResponse(
        message="Fetched campus academic calendar events",
        data={
            "events": [
                {"title": "Mid-Term Examinations", "date": "2026-09-15", "category": "ACADEMIC"},
                {"title": "Annual Hackathon & Placement Fair", "date": "2026-10-05", "category": "CAMPUS_WIDE"},
            ]
        }
    )


@router.get(Endpoints.DEAN_LEADERBOARD)
async def get_dean_leaderboard():
    return GenericApiResponse(
        message="Fetched department performance leaderboard",
        data={
            "leaderboard": [
                {"rank": 1, "department": "CSE", "score": 96.5, "badge": "Top Performer"},
                {"rank": 2, "department": "ISE", "score": 92.4, "badge": "High Growth"},
                {"rank": 3, "department": "ECE", "score": 89.1, "badge": "Consistent"},
            ]
        }
    )


@router.get(Endpoints.DEAN_PLACEMENT_ANALYSIS)
async def get_dean_placement_analysis():
    return GenericApiResponse(
        message="Fetched executive placement summary",
        data={
            "total_students": 1200,
            "placed_students": 1042,
            "placement_rate": "86.8%",
            "highest_package_lpa": 48.0,
            "avg_package_lpa": 12.4
        }
    )


@router.get(Endpoints.DEAN_CAMPUS_INTELLIGENCE)
async def get_dean_campus_intelligence():
    return GenericApiResponse(
        message="Fetched Genie campus-wide intelligence overview",
        data={
            "overall_health_score": 94,
            "active_students": 4500,
            "faculty_count": 280,
            "key_insights": [
                "Placement readiness is up 14% compared to Q2",
                "Library usage peaked during exam prep week"
            ]
        }
    )


@router.post(Endpoints.DEAN_WHAT_IF_SIMULATOR)
async def run_dean_what_if_simulator(payload: Dict[str, Any]):
    return GenericApiResponse(
        message="Simulated budget and resource reallocation impact",
        data={
            "simulation_id": "sim_9918",
            "parameter_changes": payload,
            "projected_gpa_gain": "+0.35",
            "projected_placement_increase": "+6.2%",
            "roi_ratio": "3.4x"
        }
    )


@router.get(Endpoints.DEAN_HIDDEN_PROBLEMS)
async def get_dean_hidden_problems():
    return GenericApiResponse(
        message="Fetched AI-detected hidden campus bottlenecks",
        data={
            "issues": [
                {"severity": "HIGH", "area": "3rd Year Attendance", "detail": "Drop noticed in 8 AM slots across 3 departments"},
                {"severity": "MEDIUM", "area": "Lab 4 Capacity", "detail": "Overcrowding predicted during Tuesday afternoon batches"}
            ]
        }
    )


@router.post(Endpoints.DEAN_BUDGET_OPTIMIZER)
async def run_dean_budget_optimizer(payload: Dict[str, Any]):
    return GenericApiResponse(
        message="Generated optimal budget allocation strategy",
        data={
            "recommended_allocation": [
                {"category": "Cloud & AI Labs", "amount_inr": 2500000},
                {"category": "Research Grants", "amount_inr": 1800000},
                {"category": "Student Skill Workshops", "amount_inr": 1200000}
            ]
        }
    )


@router.get(Endpoints.DEAN_OPPORTUNITY_EQUITY)
async def get_dean_opportunity_equity():
    return GenericApiResponse(
        message="Fetched resource allocation equity metrics",
        data={
            "equity_index": 0.91,
            "gender_diversity_rate": "44%",
            "interdept_opportunity_score": "High Balance"
        }
    )
