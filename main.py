"""
CT-Toolkit Integration Test Application

Default entry point. Mounts all test-scenario endpoints under the /test prefix.
Run with: uv run uvicorn main:app --reload
"""
from fastapi import FastAPI
from tests.test_router import router as test_router

app = FastAPI(
    title="CT-Toolkit Integration Tests",
    description=(
        "FastAPI application for validating all features of the ct-toolkit OSS package. "
        "Visit /docs for the interactive Swagger UI."
    ),
    version="1.0.0",
)


@app.get("/", tags=["Health"])
def home():
    """Root health-check endpoint."""
    return {
        "message": "System is healthy. Visit /docs for the test endpoints.",
        "test_prefix": "/test",
    }


# Mount all test scenario endpoints under /test
app.include_router(test_router, prefix="/test", tags=["CT-Toolkit Tests"])