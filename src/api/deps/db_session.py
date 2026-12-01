from fastapi import Request, Depends
from src.api.app_resources import AppResources


async def get_resources(request: Request) -> AppResources:
    return request.app.state.resources


async def get_db(resources: AppResources = Depends(get_resources)):
    async with resources.session_factory() as session:
        yield session


"""
async def get_db(resource=Depends(get_resources)):
    session = SessionLocal()
    try:
        yield session
    finally:
        await session.close()
"""
