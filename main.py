from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from slowapi.errors import RateLimitExceeded
from app.core.rate_limiter import limiter
from app.routes.analyze import router as analyze_router
import logging

# Logging setup
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Trade Opportunities API",
    description="Analyzes Indian market sectors and returns trade opportunity reports",
    version="1.0.0"
)

# Rate limiter
app.state.limiter = limiter

# CORS (like in Express)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rate limit error handler
@app.exception_handler(RateLimitExceeded)
async def rate_limit_handler(request: Request, exc: RateLimitExceeded):
    return JSONResponse(
        status_code=429,
        content={"error": "Rate limit exceeded", "detail": "Max 5 requests per minute"}
    )

# Register routes
app.include_router(analyze_router, tags=["Analysis"])

@app.get("/")
async def root():
    return {
        "message": "Trade Opportunities API is running!",
        "usage": "GET /analyze/{sector} with header X-API-Key: tradeapi2024",
        "example": "/analyze/pharmaceuticals",
        "docs": "/docs"
    }