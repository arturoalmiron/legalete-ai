#!/usr/bin/env python3
"""
Test script to check the civil law database and embeddings compatibility
"""

import os
from langchain_chroma import Chroma
from config import LawGlanceConfig

def test_database():
    print("🔍 Testing Civil Law Database")
    print("=" * 40)
    
    try:
        # Initialize configuration
        config = LawGlanceConfig()
        embeddings = config.get_embeddings()
        
        print(f"📊 Using embeddings: {config.api_provider}")
        
        # Try to load the database
        print("🔄 Loading database...")
        vector_store = Chroma(
            persist_directory="chroma_db_civil_law",
            embedding_function=embeddings
        )
        
        # Test basic retrieval
        print("🔍 Testing retrieval...")
        results = vector_store.similarity_search("código civil", k=3)
        
        print(f"✅ Found {len(results)} results")
        for i, doc in enumerate(results):
            print(f"\n📄 Result {i+1}:")
            print(f"Content preview: {doc.page_content[:200]}...")
            print(f"Metadata: {doc.metadata}")
        
        # Test with score threshold
        print("\n🎯 Testing with score threshold...")
        retriever = vector_store.as_retriever(
            search_type="similarity_score_threshold",
            search_kwargs={"k": 5, "score_threshold": 0.3}
        )
        
        threshold_results = retriever.get_relevant_documents("¿Qué es el código civil?")
        print(f"✅ Found {len(threshold_results)} results with threshold")
        
        if len(threshold_results) == 0:
            print("⚠️  No results found with current threshold. This explains why RAG isn't working!")
            
            # Try with lower threshold
            print("🔄 Trying with lower threshold (0.1)...")
            retriever_low = vector_store.as_retriever(
                search_type="similarity_score_threshold",
                search_kwargs={"k": 5, "score_threshold": 0.1}
            )
            low_results = retriever_low.get_relevant_documents("¿Qué es el código civil?")
            print(f"✅ Found {len(low_results)} results with lower threshold")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        print("\n💡 This might be an embedding compatibility issue.")
        print("The database was likely created with OpenAI embeddings but you're now using Gemini.")
        print("Solution: Re-ingest the documents with Gemini embeddings.")

if __name__ == "__main__":
    test_database()
