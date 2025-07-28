"""
Document Ingestion Pipeline for LawGlance
This script processes legal documents and adds them to the ChromaDB vector store.
"""

import os
import shutil
from pathlib import Path
from typing import List, Optional
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import (
    PyMuPDFLoader, 
    TextLoader, 
    Docx2txtLoader,
    UnstructuredMarkdownLoader
)
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

class DocumentIngestion:
    """Handles document processing and ingestion into ChromaDB"""
    
    def __init__(self, api_provider: str = "kimi", persist_directory: str = "chroma_db_legal_bot_part1"):
        """
        Initialize the document ingestion system
        
        Args:
            api_provider: "kimi", "gemini", or "openai"
            persist_directory: Directory to store ChromaDB
        """
        load_dotenv()
        self.api_provider = api_provider.lower()
        self.persist_directory = persist_directory
        
        # Initialize embeddings based on provider
        if self.api_provider == "openai":
            openai_api_key = os.getenv('OPENAI_API_KEY')
            if not openai_api_key:
                raise ValueError("OPENAI_API_KEY not found in environment variables")
            self.embeddings = OpenAIEmbeddings(openai_api_key=openai_api_key)
        elif self.api_provider == "gemini":
            google_api_key = os.getenv('GOOGLE_API_KEY')
            if not google_api_key:
                raise ValueError("GOOGLE_API_KEY not found in environment variables")
            self.embeddings = GoogleGenerativeAIEmbeddings(
                model="models/embedding-001",
                google_api_key=google_api_key
            )
        elif self.api_provider == "kimi":
            # Kimi uses Gemini embeddings as fallback (avoids OpenAI quota issues)
            google_api_key = os.getenv('GOOGLE_API_KEY')
            if not google_api_key:
                raise ValueError("GOOGLE_API_KEY not found in environment variables (required for embeddings when using Kimi)")
            self.embeddings = GoogleGenerativeAIEmbeddings(
                model="models/embedding-001",
                google_api_key=google_api_key
            )
        else:
            raise ValueError("api_provider must be 'kimi', 'openai', or 'gemini'")
        
        # Initialize text splitter
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len,
            separators=["\n\n", "\n", " ", ""]
        )
    
    def load_document(self, file_path: str):
        """Load a document based on its file extension"""
        file_path = Path(file_path)
        extension = file_path.suffix.lower()
        
        try:
            if extension == '.pdf':
                loader = PyMuPDFLoader(str(file_path))
            elif extension == '.txt':
                loader = TextLoader(str(file_path), encoding='utf-8')
            elif extension in ['.docx', '.doc']:
                loader = Docx2txtLoader(str(file_path))
            elif extension == '.md':
                loader = UnstructuredMarkdownLoader(str(file_path))
            else:
                print(f"Unsupported file format: {extension}")
                return None
            
            documents = loader.load()
            print(f"✅ Loaded {len(documents)} document(s) from {file_path.name}")
            return documents
            
        except Exception as e:
            print(f"❌ Error loading {file_path.name}: {str(e)}")
            return None
    
    def process_documents(self, documents):
        """Split documents into chunks"""
        if not documents:
            return []
        
        splits = self.text_splitter.split_documents(documents)
        print(f"📄 Split into {len(splits)} chunks")
        return splits
    
    def create_new_vector_store(self, documents):
        """Create a new vector store with documents"""
        if not documents:
            print("❌ No documents to process")
            return None
        
        # Remove existing vector store if it exists
        if os.path.exists(self.persist_directory):
            print(f"🗑️  Removing existing vector store: {self.persist_directory}")
            shutil.rmtree(self.persist_directory)
        
        print(f"🔄 Creating new vector store with {len(documents)} document chunks...")
        vector_store = Chroma.from_documents(
            documents=documents,
            embedding=self.embeddings,
            persist_directory=self.persist_directory
        )
        
        print(f"✅ Vector store created successfully at {self.persist_directory}")
        return vector_store
    
    def add_to_existing_vector_store(self, documents):
        """Add documents to existing vector store"""
        if not documents:
            print("❌ No documents to process")
            return None
        
        if not os.path.exists(self.persist_directory):
            print("❌ Vector store doesn't exist. Use create_new_vector_store instead.")
            return None
        
        print(f"📚 Loading existing vector store from {self.persist_directory}")
        vector_store = Chroma(
            persist_directory=self.persist_directory,
            embedding_function=self.embeddings
        )
        
        print(f"➕ Adding {len(documents)} new document chunks...")
        vector_store.add_documents(documents)
        
        print("✅ Documents added successfully to existing vector store")
        return vector_store
    
    def ingest_directory(self, directory_path: str, create_new: bool = True):
        """
        Ingest all supported documents from a directory
        
        Args:
            directory_path: Path to directory containing documents
            create_new: If True, creates new vector store. If False, adds to existing.
        """
        directory_path = Path(directory_path)
        if not directory_path.exists():
            print(f"❌ Directory not found: {directory_path}")
            return None
        
        print(f"🔍 Scanning directory: {directory_path}")
        
        # Find all supported files
        supported_extensions = ['.pdf', '.txt', '.docx', '.doc', '.md']
        all_files = []
        for ext in supported_extensions:
            all_files.extend(directory_path.glob(f"*{ext}"))
        
        if not all_files:
            print("❌ No supported files found in directory")
            return None
        
        print(f"📁 Found {len(all_files)} supported files")
        
        # Process all files
        all_documents = []
        for file_path in all_files:
            documents = self.load_document(file_path)
            if documents:
                splits = self.process_documents(documents)
                all_documents.extend(splits)
        
        if not all_documents:
            print("❌ No documents were successfully processed")
            return None
        
        print(f"📊 Total document chunks to ingest: {len(all_documents)}")
        
        # Create or update vector store
        if create_new:
            return self.create_new_vector_store(all_documents)
        else:
            return self.add_to_existing_vector_store(all_documents)

def main():
    """Main function for command-line usage"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Ingest legal documents into ChromaDB")
    parser.add_argument("--directory", "-d", required=True, help="Directory containing documents to ingest")
    parser.add_argument("--api-provider", "-a", choices=["openai", "gemini"], default="openai", 
                       help="API provider for embeddings (default: openai)")
    parser.add_argument("--create-new", action="store_true", 
                       help="Create new vector store (default: add to existing)")
    parser.add_argument("--persist-dir", default="chroma_db_legal_bot_part1",
                       help="ChromaDB persistence directory")
    
    args = parser.parse_args()
    
    try:
        ingestion = DocumentIngestion(
            api_provider=args.api_provider,
            persist_directory=args.persist_dir
        )
        
        vector_store = ingestion.ingest_directory(
            directory_path=args.directory,
            create_new=args.create_new
        )
        
        if vector_store:
            print("🎉 Document ingestion completed successfully!")
        else:
            print("❌ Document ingestion failed")
            
    except Exception as e:
        print(f"❌ Error during ingestion: {str(e)}")

if __name__ == "__main__":
    main()
