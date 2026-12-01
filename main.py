from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference
from src.api.bootstrap import create_app

app: FastAPI = create_app()


@app.get("/health")
def home():
    return "soqm here"


@app.get(
    "/get_started",
    include_in_schema=False,
)
async def scalar_docs():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title="ISQM API",
    )
