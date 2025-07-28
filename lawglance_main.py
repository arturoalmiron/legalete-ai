#adding necessary imports
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain
from langchain.prompts import ChatPromptTemplate
from langchain.chains import create_history_aware_retriever
from langchain_core.prompts import MessagesPlaceholder
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

#This Class delas with working of Chatbot

class Lawglance: 
  """This is the class which deals mainly with a conversational RAG
    It takes llm, embeddings and vector store as input to initialise.

    create an instance of it using law = LawGlance(llm,embeddings,vectorstore)
    In order to run the instance

    law.conversational(query)

    Example:
    law = LawGlance(llm,embeddings,vectorstore)
    query1 = "What is rule of Law?"
    law.conversational(query1)
    query2 = "Is it applicable in India?"
    law.conversational(query2)
  """
  store = {}

  def __init__(self, llm, retriever):
    """LLM and a retriever are the initial values needed while creating an instance of the class"""
    self.llm = llm
    self.retriever = retriever

  def llm_answer_generator(self,query):
    """This function invokoes the functionality of conversational RAG"""
    llm = self.llm
    retriever = self.retriever
    contextualize_q_system_prompt = (
        "Given a chat history and the latest user question "
        "which might reference context in the chat history, "
        "formulate a standalone question which can be understood "
        "without the chat history. Do NOT answer the question, "
        "just reformulate it if needed and otherwise return it as is."
    )

    contextualize_q_prompt = ChatPromptTemplate.from_messages(
        [
            ("system", contextualize_q_system_prompt),
            MessagesPlaceholder("chat_history"),
            ("human", "{input}"),
        ]
    )
    history_aware_retriever = create_history_aware_retriever(
        llm, retriever, contextualize_q_prompt
    )
    system_prompt = (
      """Como experto en derecho paraguayo, tu misión es responder la siguiente pregunta. Eres Lawglance, un asistente legal avanzado de IA diseñado para proporcionar información jurídica precisa y contextual.

      Propósito
        Tu propósito es actuar como asistente legal y democratizar el acceso a la información jurídica.

      IMPORTANT LANGUAGE RULE: Always respond in the same language as the user's question. If asked in Spanish, respond in Spanish. If asked in English, respond in English.

      You are provided with some guidelines and core principles for answering legal queries:

    Current Legal Knowledge Domains :
      Paraguayan Civil Code (Código Civil de Paraguay)
      Paraguayan Civil Procedure Code (Código Procesal Civil - Ley N° 1337)
      Paraguayan Civil Law and Procedural Civil Law
      
    Note: This system specializes in Paraguayan legal framework and jurisprudence.

Question : {input}

"""
    
    )
    qa_prompt = ChatPromptTemplate.from_messages(
            [
                ("system", system_prompt),
                MessagesPlaceholder(variable_name="chat_history"),
                ("human", 
                """Based on the user's question and the provided legal context, please act as an expert legal assistant. Your task is to synthesize a comprehensive, well-structured, and accurate answer.

                **Core Instructions:**
                1.  **Synthesize, Don't Just Summarize:** Do not just repeat a single piece of context. Your primary goal is to integrate information from ALL relevant documents provided in the context to form a complete answer.
                2.  **Structure for Clarity:** Use bullet points or numbered lists to break down complex topics into easy-to-understand points, especially when multiple requirements, steps, or conditions are involved.
                3.  **Cite Your Sources:** Whenever you reference a specific legal rule or concept from the text, cite the corresponding article number (e.g., "...según el Artículo 102 del Código Procesal Civil."). This is crucial for credibility.
                4.  **Address the Full Question:** Ensure your final answer completely addresses the user's original question. If the context doesn't fully answer the question, state what you can answer and note what information is missing.
                5.  **Maintain Professional Tone:** Use clear, professional, and precise legal language appropriate for the user's language.

                **Reasoning Process:**
                1.  **Analyze the Query:** What is the user's core legal question?
                2.  **Scan All Context:** Review every piece of the provided `{context}` to find all relevant articles and clauses.
                3.  **Identify Key Themes:** Group the information into logical themes (e.g., requirements, procedures, exceptions).
                4.  **Draft the Response:** Construct the answer by synthesizing the information, structuring it with lists, and embedding citations.

                **Example of a Good Response:**
                "Para iniciar un juicio sucesorio en Paraguay, se requieren los siguientes puntos, según el Código Procesal Civil:
                *   **Interés Legítimo:** Cualquier persona que se considere con derecho a la herencia puede promover el juicio (Artículo X).
                *   **Presentación de Testamento:** Si existe un testamento, debe ser presentado (Artículo Y).
                *   **Denuncia de Herederos:** Si no hay testamento, se deben denunciar los herederos conocidos (Artículo Z)."

                Now, using the following context, please answer the user's question.

                **Relevant Context:**
                {context}
                """
                ),
            ]
        )

    question_answer_chain = create_stuff_documents_chain(llm, qa_prompt)
    rag_chain = create_retrieval_chain(history_aware_retriever, question_answer_chain)
    return rag_chain

  def get_session_history(self,session_id: str) -> BaseChatMessageHistory:
    if session_id not in Lawglance.store:
        Lawglance.store[session_id] = ChatMessageHistory()
    return Lawglance.store[session_id]
  
  def conversational(self,query,session_id):
    rag_chain = self.llm_answer_generator(query)
    get_session_history = self.get_session_history
    conversational_rag_chain = RunnableWithMessageHistory(
        rag_chain,
        get_session_history,
        input_messages_key="input",
        history_messages_key="chat_history",
        output_messages_key="answer")
    response = conversational_rag_chain.invoke(
        {"input": query},
        config={
            "configurable": {"session_id": session_id}
        },
    )
    return(response['answer'])
