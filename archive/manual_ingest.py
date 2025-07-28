#!/usr/bin/env python3
"""
Manual ingestion script that creates a new database with a different name
to avoid file locking issues
"""

import os
import sys
from document_ingestion import DocumentIngestion

def main():
    print("🏛️ LawGlance Manual Document Ingestion")
    print("=" * 50)
    
    # Check if data/civil directory exists
    civil_dir = "data/civil"
    if not os.path.exists(civil_dir):
        print(f"❌ Directory not found: {civil_dir}")
        return
    
    # Get API provider from environment
    from dotenv import load_dotenv
    load_dotenv()
    
    api_provider = os.getenv('API_PROVIDER', 'openai').lower()
    print(f"🔧 Using API Provider: {api_provider.upper()}")
    
    # Use a new database name to avoid conflicts
    new_db_name = "chroma_db_civil_law"
    old_db_name = "chroma_db_legal_bot_part1"
    
    print(f"\n📚 Creating new database: {new_db_name}")
    print("This avoids conflicts with any existing database locks.")
    
    try:
        # Initialize document ingestion with new database name
        ingestion = DocumentIngestion(
            api_provider=api_provider,
            persist_directory=new_db_name
        )
        
        # Ingest documents
        print("🔄 Processing and ingesting documents...")
        vector_store = ingestion.ingest_directory(
            directory_path=civil_dir,
            create_new=True
        )
        
        if vector_store:
            print(f"\n✅ SUCCESS! Documents ingested into: {new_db_name}")
            print("\n📝 Next steps:")
            print("1. Stop any running Streamlit applications")
            print(f"2. Rename '{old_db_name}' to '{old_db_name}_backup' (if you want to keep it)")
            print(f"3. Rename '{new_db_name}' to '{old_db_name}'")
            print("4. Restart your Streamlit application")
            
            print("\n💻 Or run these commands:")
            if os.path.exists(old_db_name):
                print(f"   move {old_db_name} {old_db_name}_backup")
            print(f"   move {new_db_name} {old_db_name}")
            
        else:
            print("\n❌ FAILED! Document ingestion was not successful.")
            
    except Exception as e:
        print(f"\n❌ ERROR during ingestion: {str(e)}")

if __name__ == "__main__":
    main()
