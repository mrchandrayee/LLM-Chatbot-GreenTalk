"""
Startup module for initializing the vector store with documents
"""

import os
import logging
from pathlib import Path
from app.services.document_processor import DocumentProcessor

logger = logging.getLogger(__name__)

async def initialize_vector_store():
    """Initialize vector store with documents from data folder"""
    try:
        logger.info("Initializing vector store...")
        
        # Initialize document processor
        processor = DocumentProcessor()
        
        # Get data folder path
        data_folder = Path(__file__).parent.parent.parent / "data"
        
        if not data_folder.exists():
            logger.warning(f"Data folder does not exist: {data_folder}")
            logger.info("Vector store initialized without documents")
            return
        
        # Check if we already have documents
        stats = processor.get_collection_stats()
        if stats['document_count'] > 0:
            logger.info(f"Vector store already contains {stats['document_count']} document chunks")
            return
        
        logger.info(f"Loading documents from: {data_folder}")
        
        # Process all PDF documents
        results = processor.process_documents_folder(str(data_folder))
        
        logger.info(f"Document loading completed. "
                   f"Processed: {results['processed_files']}, "
                   f"Failed: {results['failed_files']}, "
                   f"Skipped: {results['skipped_files']}")
        
        # Log final stats
        final_stats = processor.get_collection_stats()
        logger.info(f"Vector store now contains {final_stats['document_count']} document chunks")
        
    except Exception as e:
        logger.error(f"Error initializing vector store: {e}")
        # Don't raise the error as we want the app to start even if document loading fails
