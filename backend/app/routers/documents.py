from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
from typing import List, Optional
import os
import aiofiles

from app.database.database import get_db
from app.schemas.schemas import Document, DocumentType, DocumentCategory, User
from app.services.auth_service import AuthService
from app.services.document_service import DocumentService
from app.services.document_processor import DocumentProcessor

router = APIRouter()

@router.get("/", response_model=List[Document])
async def get_documents(
    document_type: Optional[DocumentType] = None,
    category: Optional[DocumentCategory] = None,
    search: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get list of environmental documents"""
    document_service = DocumentService(db)
    documents = document_service.get_documents(
        document_type=document_type,
        category=category,
        search=search,
        skip=skip,
        limit=limit
    )
    return documents

@router.get("/{document_id}", response_model=Document)
async def get_document(
    document_id: int,
    db: Session = Depends(get_db)
):
    """Get a specific document by ID"""
    document_service = DocumentService(db)
    document = document_service.get_document(document_id)
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )
    return document

@router.get("/search/content")
async def search_document_content(
    query: str,
    category: Optional[DocumentCategory] = None,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """Search within document content using vector similarity"""
    document_service = DocumentService(db)
    results = await document_service.search_content(
        query=query,
        category=category,
        limit=limit
    )
    return {"results": results, "query": query, "total": len(results)}

@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    title: str = None,
    document_type: DocumentType = DocumentType.GUIDELINE,
    category: DocumentCategory = DocumentCategory.GENERAL,
    description: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(AuthService.get_current_admin_user)  # Admin only
):
    """Upload a new environmental document (Admin only)"""
    
    # Validate file type
    if not file.filename.lower().endswith('.pdf'):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only PDF files are supported"
        )
    
    # Create upload directory if it doesn't exist
    upload_dir = "data/uploaded"
    os.makedirs(upload_dir, exist_ok=True)
    
    # Save file
    file_path = os.path.join(upload_dir, file.filename)
    async with aiofiles.open(file_path, 'wb') as f:
        content = await file.read()
        await f.write(content)
    
    # Create document record
    document_service = DocumentService(db)
    document = document_service.create_document(
        title=title or file.filename,
        filename=file.filename,
        file_path=file_path,
        document_type=document_type,
        category=category,
        description=description
    )
    
    # Process document in background
    processor = DocumentProcessor()
    await processor.process_single_document(file_path, document.id)
    
    return {"message": "Document uploaded and processed successfully", "document": document}

@router.get("/categories/list")
async def get_document_categories():
    """Get list of document categories with counts"""
    # This could be enhanced to include document counts per category
    categories = [
        {"code": "air", "name": "Air Pollution", "description": "Air quality and pollution control"},
        {"code": "water", "name": "Water Resources", "description": "Water pollution and conservation"},
        {"code": "waste", "name": "Waste Management", "description": "Solid, liquid, and hazardous waste"},
        {"code": "wildlife", "name": "Wildlife Protection", "description": "Wildlife conservation and protection"},
        {"code": "forest", "name": "Forest Conservation", "description": "Forest conservation and management"},
        {"code": "biodiversity", "name": "Biodiversity", "description": "Biological diversity conservation"},
        {"code": "climate", "name": "Climate Change", "description": "Climate action and sustainability"},
        {"code": "pollution", "name": "Pollution Control", "description": "General pollution control measures"},
        {"code": "general", "name": "General", "description": "General environmental guidelines"}
    ]
    return {"categories": categories}

@router.get("/types/list")
async def get_document_types():
    """Get list of document types"""
    types = [
        {"code": "act", "name": "Act", "description": "Environmental legislation and acts"},
        {"code": "rule", "name": "Rules", "description": "Rules and regulations"},
        {"code": "guideline", "name": "Guidelines", "description": "Government guidelines and circulars"},
        {"code": "standard", "name": "Standards", "description": "Environmental standards and norms"},
        {"code": "policy", "name": "Policy", "description": "Environmental policies and frameworks"}
    ]
    return {"types": types}

@router.get("/{document_id}/download")
async def download_document(
    document_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(AuthService.get_current_user)
):
    """Download a document file"""
    document_service = DocumentService(db)
    document = document_service.get_document(document_id)
    
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )
    
    if not os.path.exists(document.file_path):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document file not found on server"
        )
    
    from fastapi.responses import FileResponse
    return FileResponse(
        path=document.file_path,
        filename=document.filename,
        media_type='application/pdf'
    )
