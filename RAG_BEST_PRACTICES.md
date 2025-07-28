# A Playbook for Building High-Quality RAG Systems

This document outlines the best practices and core principles for developing advanced Retrieval-Augmented Generation (RAG) systems. The philosophy is built on three pillars: **Intelligent Data**, **Advanced Retrieval**, and **Sophisticated Prompting**.

---

## Pillar 1: Intelligent Data (The Foundation)

The quality of your RAG system is fundamentally limited by the quality of the data it can retrieve. Garbage in, garbage out. The goal of the ingestion and chunking phase is to create a knowledge base that is as clear, structured, and context-rich as possible.

### Key Principles:

*   **Chunk Semantically, Not Arbitrarily:** Avoid generic, fixed-size text splitting. Instead, split documents based on their natural semantic structure. The ideal chunk is a self-contained unit of meaning.
    *   **Example (Legal Docs):** Instead of splitting a 500-page legal code into 1000-character chunks, split it so that **each chunk is one complete article**.
    *   **Example (API Docs):** Split by function or class definition.
    *   **Example (Meeting Transcripts):** Split by speaker turn or agenda item.

*   **Enrich Chunks with Metadata:** Metadata provides crucial context that the retriever can use to filter and prioritize information. Always attach relevant structural information to each chunk.
    *   **Example (Legal Docs):** For each article chunk, add metadata for its `source_file`, `title`, and `chapter`. This allows the system to understand the article's place within the broader document.
    *   **Example (General Docs):** Add metadata for `author`, `creation_date`, `section_header`, etc.

*   **Create a Dedicated Ingestion Script:** For any serious project, create a dedicated, repeatable script (e.g., `intelligent_ingest.py`) to handle this logic. This ensures consistency and makes it easy to re-process your data as you refine your strategy.

---

## Pillar 2: Advanced Retrieval (Finding the Right Information)

Once you have a high-quality knowledge base, the next challenge is to retrieve the most relevant information for a given query. A single retrieval method is often insufficient.

### Key Principles:

*   **Implement Hybrid Search:** Combine the strengths of different retrieval methods.
    1.  **Keyword Search (e.g., BM25):** Excellent for finding exact matches and specific terms (like "Article 732"). It prioritizes *precision*.
    2.  **Semantic/Vector Search (e.g., ChromaDB):** Excellent for finding conceptually related information, even if the keywords don't match. It prioritizes *recall* and understanding user intent.
    *   **Implementation:** Use an `EnsembleRetriever` (like in LangChain) to run both searches in parallel and merge the results.

*   **Use a Re-ranking Layer:** The initial retrieval pool from hybrid search can be large and noisy. A re-ranker acts as a second, more sophisticated filter to ensure only the most relevant documents are passed to the AI.
    *   **How it Works:** A cross-encoder model (e.g., `cross-encoder/ms-marco-MiniLM-L-6-v2`) takes the user's query and each retrieved document and gives it a direct relevance score.
    *   **Benefit:** This dramatically improves the signal-to-noise ratio of the context provided to the LLM, leading to more accurate and less "confused" answers.

---

## Pillar 3: Sophisticated Prompting (Guiding the AI)

The final step is to instruct the Large Language Model (LLM) on how to use the retrieved context to generate the final answer. A great prompt has two components: **a clear set of instructions** and **a strong persona**.

### Key Principles:

*   **Provide Detailed Instructions:** Don't assume the AI knows what a "good" answer looks like. Tell it exactly how to behave.
    *   **Good Instructions:** "Synthesize information from all retrieved documents. Use bullet points for clarity. Cite your sources by referencing the article number from the metadata."
    *   **Bad Instructions:** "Answer the question using the context."

*   **Assign an Expert Persona:** Tell the AI *who to be*. This is a powerful way to influence the tone, depth, and style of the answer.
    *   **Example:** Prepending the prompt with `"Como experto en derecho paraguayo, tu misión es responder la siguiente pregunta."` encourages a more thorough and authoritative response than a generic prompt.

*   **Structure the Prompt Logically:** Separate the persona, core instructions, context, and the final question. This makes it easier for the model to understand its task.
