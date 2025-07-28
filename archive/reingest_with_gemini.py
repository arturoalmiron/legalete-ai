#!/usr/bin/env python3
"""
Quick script to re-ingest civil law documents with Gemini embeddings
"""

import os
import shutil
from document_ingestion import DocumentIngestion

def main():
    print("🔄 Re-ingesting Civil Law Documents with Gemini Embeddings")
    print("=" * 60)
    
    # Remove the old database that was created with OpenAI embeddings
    old_db = "chroma_db_civil_law"
    if os.path.exists(old_db):
        print(f"🗑️  Removing old database: {old_db}")
        shutil.rmtree(old_db)
    
    try:
        # Create new database with Gemini embeddings
        print("🚀 Creating new database with Gemini embeddings...")
        ingestion = DocumentIngestion(
            api_provider="gemini",  # Force Gemini
            persist_directory=old_db
        )
        
        # Ingest documents
        vector_store = ingestion.ingest_directory(
            directory_path="data/civil",
            create_new=True
        )
        
        if vector_store:
            print("✅ SUCCESS! Civil law documents re-ingested with Gemini embeddings!")
            print("🎉 Your system should now work properly with Spanish queries.")
        else:
            print("❌ Failed to create database")
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    main()
