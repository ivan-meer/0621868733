from fastapi import FastAPI

app = FastAPI(
    title="MusicVerse API Gateway",
    description="The central API for the MusicVerse platform, orchestrating AI services and Telegram integration.",
    version="0.1.0",
)


@app.get("/")
def read_root():
    """A simple endpoint to confirm the API is running."""
    return {"status": "ok", "message": "Welcome to the MusicVerse API Gateway!"}


@app.get("/health")
def health_check():
    """Health check endpoint for monitoring."""
    return {"status": "healthy"}
