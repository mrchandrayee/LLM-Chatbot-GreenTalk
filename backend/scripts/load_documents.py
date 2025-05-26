#!/usr/bin/env python3
"""
Script to load all PDF documents from the data folder into the vector store
"""

import os
import sys
import logging
from pathlib import Path

# Add the parent directory to the path to import app modules
sys.path.append(str(Path(__file__).parent.parent))

from app.services.document_processor import DocumentProcessor
from app.core.config import settings

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def main():
    """Main function to load documents"""
    try:
        logger.info("Starting document loading process...")
        
        # Initialize document processor
        processor = DocumentProcessor()
        
        # Get data folder path
        data_folder = Path(__file__).parent.parent / "data"
        
        if not data_folder.exists():
            logger.error(f"Data folder does not exist: {data_folder}")
            return
        
        logger.info(f"Processing documents from: {data_folder}")
        
        # Process all PDF documents
        results = processor.process_documents_folder(str(data_folder))
        
        # Print results
        print("\n" + "="*60)
        print("DOCUMENT LOADING RESULTS")
        print("="*60)
        print(f"Total files found: {results['total_files']}")
        print(f"Successfully processed: {results['processed_files']}")
        print(f"Failed to process: {results['failed_files']}")
        print(f"Skipped (already processed): {results['skipped_files']}")
        
        if results['processed_file_names']:
            print(f"\nProcessed files:")
            for file_name in results['processed_file_names']:
                print(f"  ✓ {file_name}")
        
        if results['skipped_file_names']:
            print(f"\nSkipped files (already processed):")
            for file_name in results['skipped_file_names']:
                print(f"  - {file_name}")
        
        if results['failed_file_names']:
            print(f"\nFailed files:")
            for file_name in results['failed_file_names']:
                print(f"  ✗ {file_name}")
        
        # Get collection stats
        stats = processor.get_collection_stats()
        print(f"\nVector Store Statistics:")
        print(f"  Collection: {stats['collection_name']}")
        print(f"  Total document chunks: {stats['document_count']}")
        print(f"  Storage location: {stats['persist_directory']}")
        
        print("\n" + "="*60)
        
        if results['processed_files'] > 0:
            logger.info("Document loading completed successfully!")
        else:
            logger.warning("No new documents were processed")
            
    except Exception as e:
        logger.error(f"Error in document loading process: {e}")
        raise

if __name__ == "__main__":
    main()
