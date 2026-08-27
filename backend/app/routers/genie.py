import sys
from pathlib import Path
from typing import List
from fastapi import APIRouter
from app.core.genie_client import genie_client
from app.schemas.common import GenieQueryRequest, GenieQueryResponse

SHARED_DIR = Path(__file__).resolve().parents[3] / "shared"
if str(SHARED_DIR) not in sys.path:
    sys.path.insert(0, str(SHARED_DIR))

from endpoints import Endpoints

router = APIRouter(tags=["Databricks Genie Agent Engine"])


@router.post(Endpoints.GENIE_QUERY, response_model=GenieQueryResponse)
async def execute_genie_query(request: GenieQueryRequest):
    """
    Central Genie Agent Execution Endpoint.
    Translates user questions into Databricks SQL & structured campus intelligence.
    """
    return await genie_client.execute_genie_query(request)


@router.get(Endpoints.GENIE_HISTORY, response_model=List[GenieQueryResponse])
async def get_genie_query_history():
    """
    Get user query history with Databricks Genie Agent.
    """
    sample = await genie_client.execute_genie_query(
        GenieQueryRequest(prompt="Show overall placement readiness", context_domain="PLACEMENT")
    )
    return [sample]
