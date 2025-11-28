import pytest
from httpx import AsyncClient
from main import app


@pytest.mark.asyncio
async def test_read_root():
    """Test that the root endpoint returns a welcome message."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "message": "Welcome to the MusicVerse API Gateway!",
    }


@pytest.mark.asyncio
async def test_health_check():
    """Test that the health check endpoint returns a healthy status."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}
