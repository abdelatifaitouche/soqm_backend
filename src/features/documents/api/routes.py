from fastapi import APIRouter, Depends, File, UploadFile
from fastapi.exceptions import HTTPException
from fastapi.responses import FileResponse, JSONResponse

from src.core.pagination import Pagination
from src.features.documents.api.deps import get_queries, get_service
from src.features.documents.api.schemas import (
    CreateDocument,
    DocumentFilters,
    PaginatedResponse,
)
from src.features.documents.application.document_service import DocumentService
from src.features.documents.application.dto.create_cmd import (
    CreateDocument as CreateDocumentDTO,
)
from src.features.documents.application.dto.document_filters import (
    DocumentFilters as FiltersDTO,
)
from src.features.documents.application.query_service import DocumentQueryService
from src.features.documents.domain.document import Document

router = APIRouter(prefix="/documents")
from uuid import UUID
import httpx
from src.core.config import settings
import asyncio


async def get_drive_info(token: str):
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"https://graph.microsoft.com/v1.0/sites/{settings.SOQM_SHAREPOINT_ID}/drive",
            headers={"Authorization": f"Bearer {token}"},
        )
        if response.is_error:
            print(response.status_code, response.text)
        response.raise_for_status()
        payload = response.json()
        return payload


@router.post("/upload/")
async def upload_file(
    data: CreateDocument = Depends(),
    file: UploadFile = File(...),
    service: DocumentService = Depends(get_service),
):
    document: Document = await service.upload_file(
        CreateDocumentDTO(
            title=data.title,
            document_type=data.document_type,
            description=data.description,
            content_type=file.content_type,
            filesize=file.size,
            filename=file.filename,
            file=file.file,
        ),
    )
    return document


@router.get("/{document_id}/download")
async def download_document(
    document_id: UUID,
    service: DocumentService = Depends(get_service),
):
    path, content_type, filename = await service.download_document(document_id)
    return FileResponse(
        path,
        media_type=content_type,
    )


@router.get("")
async def list_documents(
    pagination: Pagination = Depends(),
    filters: DocumentFilters = Depends(),
    queries: DocumentQueryService = Depends(get_queries),
):
    docs = await queries.list(
        pagination,
        filters=FiltersDTO(
            status=filters.status,
            document_type=filters.document_type,
        ),
    )
    return PaginatedResponse.model_validate(docs)
