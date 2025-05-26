from sqlalchemy.orm import Session
from typing import List, Optional, Dict, Any
from datetime import datetime

from app.models.models import Document, DocumentChunk
from app.schemas.schemas import DocumentType, DocumentCategory
from app.services.document_processor import DocumentProcessor

class DocumentService:
    def __init__(self, db: Session):
        self.db = db
        self.document_processor = DocumentProcessor()

    def get_documents(
        self,
        document_type: Optional[DocumentType] = None,
        category: Optional[DocumentCategory] = None,
        search: Optional[str] = None,
        skip: int = 0,
        limit: int = 100
    ) -> List[Document]:
        """Get documents with optional filtering"""
        query = self.db.query(Document).filter(Document.is_active == True)
        
        if document_type:
            query = query.filter(Document.document_type == document_type)
        
        if category:
            query = query.filter(Document.category == category)
        
        if search:
            query = query.filter(
                Document.title.ilike(f"%{search}%") |
                Document.description.ilike(f"%{search}%")
            )
        
        return query.order_by(Document.created_at.desc()).offset(skip).limit(limit).all()

    def get_document(self, document_id: int) -> Optional[Document]:
        """Get a document by ID"""
        return self.db.query(Document).filter(
            Document.id == document_id,
            Document.is_active == True
        ).first()

    def create_document(
        self,
        title: str,
        filename: str,
        file_path: str,
        document_type: DocumentType,
        category: DocumentCategory,
        description: Optional[str] = None,
        source_url: Optional[str] = None,
        effective_date: Optional[datetime] = None
    ) -> Document:
        """Create a new document record"""
        document = Document(
            title=title,
            filename=filename,
            file_path=file_path,
            document_type=document_type,
            category=category,
            description=description,
            source_url=source_url,
            effective_date=effective_date
        )
        
        self.db.add(document)
        self.db.commit()
        self.db.refresh(document)
        return document

    async def search_content(
        self,
        query: str,
        category: Optional[DocumentCategory] = None,
        limit: int = 10
    ) -> List[Dict[str, Any]]:
        """Search document content using vector similarity"""
        
        # Use document processor to search vector database
        results = self.document_processor.search_similar_content(query, limit)
        
        # Filter by category if specified
        if category:
            filtered_results = []
            for result in results:
                metadata = result.get('metadata', {})
                if metadata.get('category') == category.value:
                    filtered_results.append(result)
            results = filtered_results
        
        # Enhance results with document information
        enhanced_results = []
        for result in results:
            metadata = result.get('metadata', {})
            document_id = metadata.get('document_id')
            
            if document_id:
                document = self.get_document(document_id)
                if document:
                    result['document'] = {
                        'id': document.id,
                        'title': document.title,
                        'type': document.document_type,
                        'category': document.category
                    }
            
            enhanced_results.append(result)
        
        return enhanced_results

    def get_document_statistics(self) -> Dict[str, Any]:
        """Get document statistics"""
        total_docs = self.db.query(Document).filter(Document.is_active == True).count()
        
        # Count by type
        type_counts = {}
        for doc_type in DocumentType:
            count = self.db.query(Document).filter(
                Document.document_type == doc_type,
                Document.is_active == True
            ).count()
            type_counts[doc_type.value] = count
        
        # Count by category
        category_counts = {}
        for category in DocumentCategory:
            count = self.db.query(Document).filter(
                Document.category == category,
                Document.is_active == True
            ).count()
            category_counts[category.value] = count
        
        return {
            'total_documents': total_docs,
            'by_type': type_counts,
            'by_category': category_counts,
            'last_updated': datetime.utcnow().isoformat()
        }
