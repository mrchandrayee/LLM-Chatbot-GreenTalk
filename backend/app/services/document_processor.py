"""
Document Processor Service for Environmental Guidelines Chatbot
Handles PDF document processing and vector storage using ChromaDB
"""

import os
import hashlib
import logging
from typing import List, Dict, Any, Optional
from pathlib import Path

from pypdf import PdfReader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.config import Settings

from app.core.config import settings

logger = logging.getLogger(__name__)


class DocumentProcessor:
    """Document processor for PDF files with vector storage."""
    
    def __init__(self):
        """Initialize the document processor."""
        # Initialize text splitter
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=getattr(settings, 'CHUNK_SIZE', 1000),
            chunk_overlap=getattr(settings, 'CHUNK_OVERLAP', 200),
            length_function=len,
            separators=["\n\n", "\n", ". ", " ", ""]
        )
        
        # Initialize embeddings model
        try:
            self.embeddings_model = SentenceTransformer('all-MiniLM-L6-v2')
            logger.info("Initialized sentence transformers embeddings model")
        except Exception as e:
            logger.error(f"Failed to initialize embeddings model: {e}")
            raise
        
        # Initialize vector database
        persist_dir = getattr(settings, 'VECTOR_DB_PERSIST_DIRECTORY', './vector_db')
        os.makedirs(persist_dir, exist_ok=True)
        
        try:
            self.chroma_client = chromadb.PersistentClient(
                path=persist_dir,
                settings=Settings(anonymized_telemetry=False)
            )
            
            # Get or create collection
            self.collection_name = "environmental_docs"
            try:
                self.collection = self.chroma_client.get_collection(self.collection_name)
                logger.info(f"Using existing collection: {self.collection_name}")
            except:
                self.collection = self.chroma_client.create_collection(
                    name=self.collection_name,
                    metadata={"description": "Environmental guidelines and regulations documents"}
                )
                logger.info(f"Created new collection: {self.collection_name}")
                
        except Exception as e:
            logger.error(f"Failed to initialize ChromaDB: {e}")
            raise
    
    def extract_text_from_pdf(self, file_path: str) -> str:
        """Extract text from PDF file."""
        try:
            reader = PdfReader(file_path)
            text = ""
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
            return text.strip()
        except Exception as e:
            logger.error(f"Error extracting text from PDF {file_path}: {e}")
            return ""

    def generate_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for a list of texts."""
        try:
            embeddings = self.embeddings_model.encode(texts, convert_to_numpy=True)
            return embeddings.tolist()
        except Exception as e:
            logger.error(f"Error generating embeddings: {e}")
            return []

    def get_file_hash(self, file_path: str) -> str:
        """Generate hash for file to check if it's already processed."""
        try:
            with open(file_path, 'rb') as f:
                file_hash = hashlib.md5(f.read()).hexdigest()
            return file_hash
        except Exception as e:
            logger.error(f"Error generating hash for file {file_path}: {e}")
            return ""

    def is_document_processed(self, file_path: str) -> bool:
        """Check if document is already processed in vector store."""
        try:
            file_hash = self.get_file_hash(file_path)
            results = self.collection.get(
                where={"file_hash": file_hash}
            )
            return len(results['ids']) > 0
        except Exception as e:
            logger.error(f"Error checking if document is processed: {e}")
            return False

    def process_pdf_document(self, file_path: str) -> bool:
        """Process a single PDF document and add to vector store."""
        try:
            logger.info(f"Processing document: {file_path}")
            
            # Check if already processed
            if self.is_document_processed(file_path):
                logger.info(f"Document already processed: {file_path}")
                return True
            
            # Extract text
            text = self.extract_text_from_pdf(file_path)
            if not text:
                logger.warning(f"No text extracted from {file_path}")
                return False
            
            # Split into chunks
            chunks = self.text_splitter.split_text(text)
            if not chunks:
                logger.warning(f"No chunks created from {file_path}")
                return False
            
            # Generate embeddings
            embeddings = self.generate_embeddings(chunks)
            if not embeddings:
                logger.error(f"Failed to generate embeddings for {file_path}")
                return False
            
            # Prepare metadata
            file_name = Path(file_path).name
            file_hash = self.get_file_hash(file_path)
            
            # Create IDs and metadata for each chunk
            ids = []
            metadatas = []
            
            for i, chunk in enumerate(chunks):
                chunk_id = f"{file_hash}_{i}"
                ids.append(chunk_id)
                
                metadata = {
                    "file_name": file_name,
                    "file_path": file_path,
                    "file_hash": file_hash,
                    "chunk_index": i,
                    "total_chunks": len(chunks),
                    "chunk_length": len(chunk),
                    "document_type": "pdf",
                    "source": "environmental_guidelines"
                }
                metadatas.append(metadata)
            
            # Add to vector store
            self.collection.add(
                documents=chunks,
                embeddings=embeddings,
                metadatas=metadatas,
                ids=ids
            )
            
            logger.info(f"Successfully processed {file_path} with {len(chunks)} chunks")
            return True
            
        except Exception as e:
            logger.error(f"Error processing document {file_path}: {e}")
            return False

    def process_documents_folder(self, folder_path: str) -> Dict[str, Any]:
        """Process all PDF documents in a folder."""
        results = {
            "total_files": 0,
            "processed_files": 0,
            "failed_files": 0,
            "skipped_files": 0,
            "processed_file_names": [],
            "failed_file_names": [],
            "skipped_file_names": []
        }
        
        try:
            folder_path = Path(folder_path)
            if not folder_path.exists():
                logger.error(f"Folder does not exist: {folder_path}")
                return results
            
            # Find all PDF files
            pdf_files = list(folder_path.glob("*.pdf"))
            results["total_files"] = len(pdf_files)
            
            logger.info(f"Found {len(pdf_files)} PDF files in {folder_path}")
            
            for pdf_file in pdf_files:
                try:
                    if self.is_document_processed(str(pdf_file)):
                        results["skipped_files"] += 1
                        results["skipped_file_names"].append(pdf_file.name)
                        logger.info(f"Skipping already processed file: {pdf_file.name}")
                        continue
                    
                    if self.process_pdf_document(str(pdf_file)):
                        results["processed_files"] += 1
                        results["processed_file_names"].append(pdf_file.name)
                    else:
                        results["failed_files"] += 1
                        results["failed_file_names"].append(pdf_file.name)
                        
                except Exception as e:
                    logger.error(f"Error processing file {pdf_file}: {e}")
                    results["failed_files"] += 1
                    results["failed_file_names"].append(pdf_file.name)
            
            logger.info(f"Processing complete. Processed: {results['processed_files']}, "
                       f"Failed: {results['failed_files']}, Skipped: {results['skipped_files']}")
            
            return results
            
        except Exception as e:
            logger.error(f"Error processing documents folder: {e}")
            return results

    def search_documents(self, query: str, n_results: int = 5) -> List[Dict[str, Any]]:
        """Search for relevant document chunks."""
        try:
            results = self.collection.query(
                query_texts=[query],
                n_results=n_results
            )
            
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
            logger.error(f"Error searching documents: {e}")
            return []

    def get_collection_stats(self) -> Dict[str, Any]:
        """Get collection statistics."""
        try:
            count = self.collection.count()
            return {
                'collection_name': self.collection_name,
                'document_count': count,
                'persist_directory': getattr(settings, 'VECTOR_DB_PERSIST_DIRECTORY', './vector_db')
            }
        except Exception as e:
            logger.error(f"Error getting collection stats: {e}")
            return {
                'collection_name': self.collection_name,
                'document_count': 0,
                'persist_directory': getattr(settings, 'VECTOR_DB_PERSIST_DIRECTORY', './vector_db'),
                'error': str(e)
            }

    def reset_collection(self) -> bool:
        """Reset (delete all documents from) the collection."""
        try:
            # Delete the collection and recreate it
            self.chroma_client.delete_collection(self.collection_name)
            self.collection = self.chroma_client.create_collection(
                name=self.collection_name,
                metadata={"description": "Environmental guidelines and regulations documents"}
            )
            logger.info(f"Reset collection: {self.collection_name}")
            return True
        except Exception as e:
            logger.error(f"Error resetting collection: {e}")
            return False
