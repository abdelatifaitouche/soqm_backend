from src.core.shared.interfaces.istorage_service import IStorageService
from src.infra.storage.sharepoint.sharepoint_auth import SharePointAuth


class SharepointService(IStorageService):
    def __init__(self, client: SharePointAuth):
        self.client: SharePointAuth = client

    async def get_upload_url(self, filename: str):
        token = await self.client.get_token()
        return

    async def get_download_url(self):
        return

    async def exists(self):
        return
