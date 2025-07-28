import os
import re
import shutil
import argparse
from langchain_community.document_loaders import DirectoryLoader, PyMuPDFLoader
from langchain_core.documents import Document
from langchain_community.vectorstores import Chroma
import chromadb
from config import LawGlanceConfig

def split_text_by_article(full_text, source_file):
    """
    Splits the full text of a legal document by article, capturing title and chapter metadata.
    """
    lines = full_text.split('\n')
    documents = []
    current_article_text = ""
    current_article_number = None
    current_title = "N/A"
    current_chapter = "N/A"

    # Regex to find articles, e.g., "Art. 1", "Art. 1.", "Art. 1°"
    article_pattern = re.compile(r"^Art\.\s*(\d+)[.°]?")

    for line in lines:
        line_stripped = line.strip()
        if not line_stripped:
            continue

        # More robust regex for Titles (e.g., TÍTULO I, LIBRO PRIMERO)
        title_match = re.match(r"^(T[ÍI]TULO|LIBRO)\s+[A-Z0-9\sIVXLCDM]+.*$", line_stripped, re.IGNORECASE)
        if title_match:
            current_title = line_stripped
            print(f"    [DEBUG] Found Title: {current_title}")
            current_chapter = "N/A" # A new title resets the chapter context
            continue

        # More robust regex for Chapters (e.g., CAPÍTULO I)
        chapter_match = re.match(r"^CAP[ÍI]TULO\s+[IVXLCDM\s]+.*$", line_stripped, re.IGNORECASE)
        if chapter_match:
            current_chapter = line_stripped
            print(f"    [DEBUG] Found Chapter: {current_chapter}")
            continue

        article_match = article_pattern.match(line_stripped)
        if article_match:
            # If we have an article stored, save it before starting the new one
            if current_article_number:
                documents.append({
                    "page_content": current_article_text.strip(),
                    "metadata": {
                        "source": source_file,
                        "title": current_title,
                        "chapter": current_chapter,
                        "article": current_article_number
                    }
                })
            
            # Start the new article
            current_article_number = article_match.group(1)
            current_article_text = line_stripped
        elif current_article_number:
            # Continue appending lines to the current article
            current_article_text += "\n" + line

    # Append the very last article processed
    if current_article_number and current_article_text:
        documents.append({
            "page_content": current_article_text.strip(),
            "metadata": {
                "source": source_file,
                "title": current_title,
                "chapter": current_chapter,
                "article": current_article_number
            }
        })
    
    return documents

def main(data_path, db_path):
    """
    Main function to run the intelligent ingestion pipeline.
    """
    print(f"Starting intelligent ingestion from '{data_path}'...")

    # 1. Clean up old database directory if it exists
    if os.path.exists(db_path):
        print(f"Removing old database at '{db_path}'...")
        shutil.rmtree(db_path)

    # 2. Load raw documents from PDF files
    loader = DirectoryLoader(
        data_path,
        glob="**/*.pdf",
        loader_cls=PyMuPDFLoader,
        show_progress=True,
        use_multithreading=True
    )
    raw_docs = loader.load()
    print(f"Loaded {len(raw_docs)} raw PDF pages.")

    # 3. Group pages by source file to process each document holistically
    docs_by_source = {}
    for doc in raw_docs:
        source = os.path.basename(doc.metadata.get('source', 'Unknown'))
        if source not in docs_by_source:
            docs_by_source[source] = []
        docs_by_source[source].append(doc.page_content)

    # 4. Process each full document to extract structured articles
    all_articles = []
    for source_name, pages in docs_by_source.items():
        print(f"--- Starting intelligent split for {source_name} ---")
        full_text = "\n".join(pages)
        articles = split_text_by_article(full_text, source_name)
        print(f"--- Found {len(articles)} articles in {source_name} ---")
        all_articles.extend(articles)

    if not all_articles:
        print("Error: No articles were extracted. Please check the document format and regex patterns.")
        return

    print(f"Total articles extracted from all documents: {len(all_articles)}")

    # 5. Get embedding model
    try:
        config = LawGlanceConfig()
        embeddings = config.get_embeddings()
        print(f"Successfully loaded embedding model from provider: {config.get_provider()}")
    except Exception as e:
        print(f"Error loading embedding model: {e}")
        return

    # 6. Create and persist the new vector store
    print(f"Creating new vector store at '{db_path}'...")
    langchain_docs = [Document(page_content=doc['page_content'], metadata=doc['metadata']) for doc in all_articles]
    
    # Create the vector store directly
    Chroma.from_documents(
        documents=langchain_docs, 
        embedding=embeddings, 
        persist_directory=db_path
    )
    print("\n--- Intelligent Ingestion Complete! ---")
    print(f"New database created at: {db_path}")
    print("You can now update your main application to point to this new directory.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Intelligently ingest legal documents into a ChromaDB vector store.")
    parser.add_argument("--data_path", default="data/civil", help="Path to the directory containing PDF documents.")
    parser.add_argument("--db_path", default="chroma_db_intelligent", help="Path to the directory where the new ChromaDB will be stored.")
    args = parser.parse_args()
    
    main(args.data_path, args.db_path)
