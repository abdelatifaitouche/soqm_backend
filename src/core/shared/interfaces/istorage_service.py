from abc import ABC, abstractmethod


class IStorageService(ABC):
    @abstractmethod
    async def get_upload_url(self, filename: str):
        raise NotImplementedError()

    @abstractmethod
    async def get_download_url(self):
        raise NotImplementedError()

    @abstractmethod
    async def exists(self):
        raise
