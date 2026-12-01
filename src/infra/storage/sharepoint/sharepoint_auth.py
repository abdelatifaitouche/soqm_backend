import asyncio
import httpx
from src.core.config import settings

TOKEN_URL: str = (
    f"https://login.microsoftonline.com/{settings.MS_TENANT_ID}/oauth2/v2.0/token"
)


class SharePointAuth:
    token = None
    _token_lock = asyncio.Lock()

    @classmethod
    async def get_token(cls):
        if cls.token:
            if await cls._is_valid_token(cls.token):
                return cls.token
        # fall back either no token, or invalid token (expired)
        # this should be thread safe
        async with cls._token_lock:
            if not cls.token:
                cls.token = await cls._ms_auth()
        return cls.token

    @classmethod
    async def _is_valid_token(cls, token):
        # some token decoding process
        return False

    @classmethod
    async def _ms_auth(cls):
        async with httpx.AsyncClient() as client:
            response = await client.post(
                TOKEN_URL,
                data={
                    "client_id": settings.MS_APP_ID,
                    "client_secret": settings.MS_SECRET_KEY,
                    "scope": "https://graph.microsoft.com/.default",
                    "grant_type": "client_credentials",
                },
            )
            response.raise_for_status()
            payload = response.json()
        return payload.get("access_token")
