import sys
from pathlib import Path
from typing import Dict, Any
from fastapi import APIRouter
from app.schemas.common import GenericApiResponse

SHARED_DIR = Path(__file__).resolve().parents[3] / "shared"
if str(SHARED_DIR) not in sys.path:
    sys.path.insert(0, str(SHARED_DIR))

from endpoints import Endpoints

router = APIRouter(tags=["Operations Head & Researchers"])


# Operations Head APIs
@router.get(Endpoints.OPERATIONS_DEMAND_PREDICTION)
async def get_demand_prediction():
    return GenericApiResponse(
        message="Fetched campus energy and facility demand forecast",
        data={
            "peak_electricity_load_kw": 420,
            "peak_water_demand_liters": 18000,
            "predicted_high_demand_building": "Block 4 Engineering Labs"
        }
    )


@router.get(Endpoints.OPERATIONS_RESOURCE_UTILIZATION)
async def get_resource_utilization():
    return GenericApiResponse(
        message="Fetched campus lab and classroom utilization rates",
        data={
            "computer_labs_utilization": "88%",
            "seminar_halls_utilization": "62%",
            "research_gpu_clusters": "94%"
        }
    )


@router.post(Endpoints.OPERATIONS_FACILITY_WHAT_IF)
async def run_facility_what_if_simulator(payload: Dict[str, Any]):
    return GenericApiResponse(
        message="Simulated facility allocation change impact",
        data={
            "simulated_change": payload,
            "congestion_reduction": "18%",
            "energy_cost_savings_inr": 45000
        }
    )


@router.get(Endpoints.OPERATIONS_MAINTENANCE_RADAR)
async def get_maintenance_radar():
    return GenericApiResponse(
        message="Fetched predictive equipment maintenance radar",
        data={
            "alerts": [
                {"equipment": "HVAC Chiller #2", "building": "Auditorium", "risk": "HIGH", "recommended_action": "Filter replacement within 48h"},
                {"equipment": "UPS Battery Bank B", "building": "Server Room", "risk": "MEDIUM", "recommended_action": "Voltage check"}
            ]
        }
    )


@router.get(Endpoints.OPERATIONS_CAMPUS_FLOW)
async def get_campus_flow():
    return GenericApiResponse(
        message="Fetched campus foot-traffic flow analytics",
        data={
            "current_density_hotspots": ["Central Canteen", "Library 1st Floor"],
            "flow_rate_per_min": 140
        }
    )


# Researchers APIs
@router.get(Endpoints.RESEARCHERS_COLLISION_DETECTOR)
async def get_research_collision_detector():
    return GenericApiResponse(
        message="Ran research project collision & overlap detector",
        data={
            "potential_duplicates": [
                {"topic": "Databricks Delta Lake Optimization", "dept1": "CSE", "dept2": "ISE", "overlap_percentage": "68%"}
            ],
            "recommendation": "Merge efforts into joint inter-departmental publication"
        }
    )


@router.post(Endpoints.RESEARCHERS_TEAM_BUILDER)
async def build_research_team(payload: Dict[str, Any]):
    return GenericApiResponse(
        message="Generated optimal research team by skill matrix",
        data={
            "team_members": [
                {"name": "Dr. Researcher A", "role": "Principal Investigator", "expertise": "Distributed Systems"},
                {"name": "Prof. Researcher B", "role": "Co-PI", "expertise": "Databricks MLflow"}
            ]
        }
    )


@router.get(Endpoints.RESEARCHERS_OPPORTUNITY_RADAR)
async def get_research_opportunity_radar():
    return GenericApiResponse(
        message="Fetched external research grants and publication calls",
        data={
            "opportunities": [
                {"title": "DST AI for Education Grant", "deadline": "2026-10-15", "funding_inr": 5000000},
                {"title": "IEEE Databricks Campus Analytics Call", "deadline": "2026-11-01", "impact_factor": 4.8}
            ]
        }
    )


@router.get(Endpoints.RESEARCHERS_UNUSED_ASSET_FINDER)
async def get_unused_research_asset_finder():
    return GenericApiResponse(
        message="Fetched available/unused research equipment and lab computing",
        data={
            "available_assets": [
                {"asset": "Nvidia A100 GPU Node #3", "location": "AI Center of Excellence", "status": "IDLE (Free next 3 days)"},
                {"asset": "High-Precision Oscilloscope", "location": "ECE Research Lab", "status": "AVAILABLE"}
            ]
        }
    )
