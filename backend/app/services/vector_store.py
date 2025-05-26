"""
Vector Store Service for Environmental Guidelines Chatbot
Handles document embeddings and similarity search using ChromaDB
"""

import os
import chromadb
from chromadb.config import Settings
from typing import List, Dict, Any, Optional
from app.core.config import settings
from app.services.document_processor import DocumentProcessor


class VectorStore:
    """Vector store for document embeddings and similarity search."""
    
    def __init__(self):
        """Initialize ChromaDB vector store."""
        self.persist_directory = getattr(settings, 'VECTOR_DB_PERSIST_DIRECTORY', './vector_db')
        
        # Ensure directory exists
        os.makedirs(self.persist_directory, exist_ok=True)
        
        # Initialize ChromaDB client
        self.client = chromadb.PersistentClient(
            path=self.persist_directory,
            settings=Settings(anonymized_telemetry=False)
        )
        
        # Get or create collection
        self.collection_name = "environmental_docs"  # Use same name as document processor
        try:
            self.collection = self.client.get_collection(self.collection_name)
        except ValueError:
            # Collection doesn't exist, create it
            self.collection = self.client.create_collection(
                name=self.collection_name,
                metadata={"description": "Environmental guidelines and regulations documents"}
            )
        
        # Initialize document processor for advanced operations
        self.document_processor = None
    
    def _get_document_processor(self):
        """Lazy initialization of document processor"""
        if self.document_processor is None:
            self.document_processor = DocumentProcessor()
        return self.document_processor
    
    def add_documents(
        self, 
        documents: List[str], 
        metadatas: List[Dict[str, Any]], 
        ids: List[str]
    ) -> None:
        """Add documents to the vector store."""
        try:
            self.collection.add(
                documents=documents,
                metadatas=metadatas,
                ids=ids
            )
        except Exception as e:
            print(f"Error adding documents to vector store: {e}")
            raise
      def similarity_search(
        self, 
        query: str, 
        n_results: int = 5,
        filter_metadata: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Search for similar documents using the document processor's search method."""
        try:
            # Use document processor's search method for consistency
            processor = self._get_document_processor()
            return processor.search_documents(query, n_results)
        except Exception as e:
            print(f"Error in similarity search, falling back to direct collection query: {e}")
            
            # Fallback to direct collection query
            try:
                where_clause = filter_metadata if filter_metadata else None
                
                results = self.collection.query(
                    query_texts=[query],
                    n_results=n_results,
                    where=where_clause
                )
                
                # Format results
                formatted_results = []
                if results['documents'] and results['documents'][0]:
                    for i, doc in enumerate(results['documents'][0]):
                        result = {
                            'content': doc,
                            'metadata': results['metadatas'][0][i] if results['metadatas'] and results['metadatas'][0] else {},
                            'id': results['ids'][0][i] if results['ids'] and results['ids'][0] else None,
                            'distance': results['distances'][0][i] if results.get('distances') and results['distances'][0] else 0.0
                        }
                        formatted_results.append(result)
                
                return formatted_results
                
            except Exception as e2:
                print(f"Error in fallback search: {e2}")
                return []
    
    def load_documents_from_folder(self, folder_path: str) -> Dict[str, Any]:
        """Load all PDF documents from a folder using the document processor."""
        try:
            processor = self._get_document_processor()
            return processor.process_documents_folder(folder_path)
        except Exception as e:
            print(f"Error loading documents from folder: {e}")
            return {
                "total_files": 0,
                "processed_files": 0,
                "failed_files": 0,
                "skipped_files": 0,
                "error": str(e)
            }
    
    def search_by_document_type(self, query: str, document_types: List[str] = None, n_results: int = 5) -> List[Dict[str, Any]]:
        """Search for documents filtered by document type or source."""
        try:
            where_clause = {}
            if document_types:
                where_clause["document_type"] = {"$in": document_types}
            
            results = self.collection.query(
                query_texts=[query],
                n_results=n_results,
                where=where_clause if where_clause else None
            )
            
            # Format results
            formatted_results = []
            if results['documents'] and results['documents'][0]:
                for i, doc in enumerate(results['documents'][0]):
                    result = {
                        'content': doc,
                        'metadata': results['metadatas'][0][i] if results['metadatas'] and results['metadatas'][0] else {},
                        'id': results['ids'][0][i] if results['ids'] and results['ids'][0] else None,
                        'distance': results['distances'][0][i] if results.get('distances') and results['distances'][0] else 0.0
                    }
                    formatted_results.append(result)
            
            return formatted_results
            
        except Exception as e:
            print(f"Error searching by document type: {e}")
            return []
    
    def delete_documents(self, ids: List[str]) -> None:
        """Delete documents from the vector store."""
        try:
            self.collection.delete(ids=ids)
        except Exception as e:
            print(f"Error deleting documents from vector store: {e}")
            raise
      def get_collection_stats(self) -> Dict[str, Any]:
        """Get collection statistics using the document processor."""
        try:
            processor = self._get_document_processor()
            return processor.get_collection_stats()
        except Exception as e:
            # Fallback to direct collection query
            try:
                count = self.collection.count()
                return {
                    'collection_name': self.collection_name,
                    'document_count': count,
                    'persist_directory': self.persist_directory
                }
            except Exception as e2:
                print(f"Error getting collection stats: {e2}")
                return {
                    'collection_name': self.collection_name,
                    'document_count': 0,
                    'persist_directory': self.persist_directory,
                    'error': str(e2)
                }
    
    def reset_collection(self) -> bool:
        """Reset (delete all documents from) the collection using the document processor."""
        try:
            processor = self._get_document_processor()
            return processor.reset_collection()
        except Exception as e:
            # Fallback to direct collection operations
            try:
                # Delete the collection and recreate it
                self.client.delete_collection(self.collection_name)
                self.collection = self.client.create_collection(
                    name=self.collection_name,
                    metadata={"description": "Environmental guidelines and regulations documents"}
                )
                return True
            except Exception as e2:
                print(f"Error resetting collection: {e2}")
                return False
