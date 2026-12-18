import os
import httpx

API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")


def check_backend_health() -> dict:
    """Stub for checking FastAPI status when backend work begins."""
    try:
        response = httpx.get(f"{API_BASE_URL}/health", timeout=2.0)
        response.raise_for_status()
        return response.json()
    except httpx.RequestError:
        return {"status": "offline", "message": "Backend not connected yet."}
