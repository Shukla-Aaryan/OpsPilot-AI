
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session

from backend.app.database.connection import get_db

router = APIRouter()


@router.get("/health")
def health_check(db: Session = Depends(get_db)):

    try:
        # Check database connectivity
        db.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "application": "OpsPilot AI",
            "database": "connected"
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail={
                "status": "unhealthy",
                "application": "OpsPilot AI",
                "database": "disconnected"
            }
        )
