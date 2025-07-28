#!/usr/bin/env python3
"""
Script to ingest civil law documents into LawGlance
This will process all documents in the data/civil directory
"""

import os
import sys
from document_ingestion import DocumentIngestion

def main():
    print("🏛️ LawGlance Document Ingestion - Civil Law Documents")
    print("=" * 60)
    
    # Check if data/civil directory exists
    civil_dir = "data/civil"
    if not os.path.exists(civil_dir):
        print(f"❌ Directory not found: {civil_dir}")
        print("Please ensure your civil law documents are in the data/civil directory")
        return
    
    # Get API provider from environment
    from dotenv import load_dotenv
    load_dotenv()
    
    api_provider = os.getenv('API_PROVIDER', 'openai').lower()
    print(f"🔧 Using API Provider: {api_provider.upper()}")
    
    # Confirm with user
    print(f"\n📁 Documents to be processed from: {civil_dir}")
    files = []
    for ext in ['.pdf', '.txt', '.docx', '.doc', '.md']:
        files.extend([f for f in os.listdir(civil_dir) if f.endswith(ext)])
    
    print(f"📄 Found {len(files)} documents:")
    for file in files:
        print(f"   - {file}")
    
    print("\n⚠️  WARNING: This will replace your existing legal database!")
    print("The current Indian legal documents will be removed and replaced with your civil law documents.")
    
    response = input("\nDo you want to continue? (y/N): ").strip().lower()
    if response != 'y':
        print("❌ Operation cancelled")
        return
    
    try:
        # Check if database is in use
        db_path = "chroma_db_legal_bot_part1"
        if os.path.exists(db_path):
            print("\n🔍 Checking if database is currently in use...")
            try:
                # Try to rename the directory to test if it's locked
                temp_name = f"{db_path}_temp_check"
                os.rename(db_path, temp_name)
                os.rename(temp_name, db_path)
                print("✅ Database is available for modification")
            except OSError as e:
                print(f"❌ Database is currently in use: {e}")
                print("\n💡 Please:")
                print("1. Stop any running Streamlit applications (Ctrl+C in terminal)")
                print("2. Close any other Python processes using the database")
                print("3. Wait a few seconds and try again")
                return
        
        # Initialize document ingestion
        print(f"\n🚀 Initializing document ingestion with {api_provider} embeddings...")
        ingestion = DocumentIngestion(
            api_provider=api_provider,
            persist_directory=db_path
        )
        
        # Ingest documents (create new vector store)
        print("🔄 Processing and ingesting documents...")
        vector_store = ingestion.ingest_directory(
            directory_path=civil_dir,
            create_new=True  # This will replace the existing database
        )
        
        if vector_store:
            print("\n🎉 SUCCESS! Your civil law documents have been ingested!")
            print("✅ The LawGlance system is now ready to answer questions about your civil law documents.")
            print("\n💡 You can now run the application with: streamlit run app.py")
        else:
            print("\n❌ FAILED! Document ingestion was not successful.")
            
    except Exception as e:
        print(f"\n❌ ERROR during ingestion: {str(e)}")
        print("\nPossible solutions:")
        print("1. Check your API key in the .env file")
        print("2. Ensure you have internet connection")
        print("3. Install missing dependencies: pip install -r requirements.txt")

if __name__ == "__main__":
    main()
