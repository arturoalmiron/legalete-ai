from langchain.retrievers import EnsembleRetriever, BM25Retriever
from langchain.retrievers.document_compressors import CrossEncoderReranker
from langchain.retrievers import ContextualCompressionRetriever
from langchain_community.cross_encoders import HuggingFaceCrossEncoder


def get_advanced_retriever(docs, vectorstore):
    """
    Creates and returns an advanced retriever that combines semantic search (ChromaDB)
    with keyword search (BM25) and adds a re-ranking layer.

    Args:
        docs (list): A list of LangChain Document objects to be indexed by BM25.
        vectorstore: The ChromaDB vector store instance.

    Returns:
        A ContextualCompressionRetriever instance.
    """
    # 1. Initialize the keyword retriever (BM25)
    bm25_retriever = BM25Retriever.from_documents(docs)
    bm25_retriever.k = 25  # Retrieve top 25 results

    # 2. Initialize the semantic retriever (from ChromaDB)
    chroma_retriever = vectorstore.as_retriever(search_kwargs={"k": 25})

    # 3. Initialize the Ensemble Retriever to combine both
    ensemble_retriever = EnsembleRetriever(
        retrievers=[bm25_retriever, chroma_retriever],
        weights=[0.5, 0.5]  # Give equal weight to both keyword and semantic search
    )

    # 4. Initialize the Cross-Encoder for re-ranking
    # This model is small but powerful for re-ranking tasks.
    model = HuggingFaceCrossEncoder(model_name="cross-encoder/ms-marco-MiniLM-L-6-v2")
    compressor = CrossEncoderReranker(model=model, top_n=15) # Return the top 15 most relevant docs

    # 5. Create the final compression retriever
    compression_retriever = ContextualCompressionRetriever(
        base_compressor=compressor, base_retriever=ensemble_retriever
    )

    return compression_retriever
