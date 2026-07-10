from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
async def health() -> dict[str, str]:
    """Liveness probe — used by dev-up.sh, deploy health checks, and the frontend."""
    return {"status": "ok"}
