from fastapi import APIRouter, Depends, Request, HTTPException
from fastapi.responses import PlainTextResponse
from slowapi import Limiter
from slowapi.util import get_remote_address
from app.core.auth import verify_api_key
from app.core.rate_limiter import limiter
from app.services.search import search_sector_data
from app.services.gemini import analyze_with_gemini
from app.models.schemas import AnalysisResponse
from datetime import datetime
import re
import logging

logger = logging.getLogger(__name__)

router = APIRouter()

VALID_SECTORS = [
    "pharmaceuticals", "technology", "agriculture", "textiles",
    "automobile", "chemicals", "electronics", "food", "energy",
    "steel", "cement", "banking", "retail", "healthcare", "education"
]

@router.get("/analyze/{sector}")
@limiter.limit("5/minute")
async def analyze_sector(
    request: Request,
    sector: str,
    api_key: str = Depends(verify_api_key)
):
    # Input validation
    sector = sector.lower().strip()

    if not re.match(r'^[a-zA-Z\s]+$', sector):
        raise HTTPException(status_code=400, detail="Sector name must contain only letters")

    if len(sector) < 3 or len(sector) > 50:
        raise HTTPException(status_code=400, detail="Sector name must be between 3 and 50 characters")

    logger.info(f"Analyzing sector: {sector}")

    try:
        # Step 1: Search for market data
        search_data = search_sector_data(sector)

        # Step 2: Analyze with Gemini
        report = await analyze_with_gemini(sector, search_data)

        # Step 3: Return markdown report
        return PlainTextResponse(
            content=report,
            media_type="text/markdown"
        )

    except Exception as e:
        logger.error(f"Analysis failed for sector {sector}: {e}")
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")