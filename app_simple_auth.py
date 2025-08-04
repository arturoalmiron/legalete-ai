import streamlit as st
import os
import random
import time
from dotenv import load_dotenv
from config import LawGlanceConfig
from lawglance_main import Lawglance
from langchain_community.vectorstores import Chroma
from simple_auth import SimpleAuth
from advanced_retriever import get_advanced_retriever
from langchain_community.document_loaders import DirectoryLoader, PyMuPDFLoader
from langchain_core.documents import Document
from database_manager import DatabaseManager
import uuid

# Set page configuration FIRST
st.set_page_config(
    page_title="Legalete - Legal AI Assistant", 
    page_icon="⚖️", 
    layout="wide"
)

# Load environment variables
load_dotenv()

# Initialize authentication
auth = SimpleAuth()

# Handle OAuth callback
if 'code' in st.query_params:
    if auth.handle_callback():
        st.success("¡Autenticación exitosa!")
        time.sleep(1)

# Check if user is authenticated
if not auth.is_authenticated():
    # Show login page
    st.markdown("""
    <div style="text-align: center; padding: 2rem;">
        <h1>⚖️ Legalete</h1>
        <h3>Asistente Legal AI Especializado en Derecho Civil Paraguayo</h3>
        <p>Professional Legal AI Assistant for Paraguayan Civil Law</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("""
        <div style="background: white; padding: 2rem; border-radius: 15px; box-shadow: 0 10px 30px rgba(0,0,0,0.1); text-align: center;">
            <h2>Acceso Profesional</h2>
            <p>Inicie sesión con su cuenta de Google para acceder a Legalete</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Google OAuth button
        auth_url = auth.get_auth_url()
        st.markdown(f"""
        <div style="text-align: center; margin: 2rem 0;">
            <a href="{auth_url}" style="
                background: #4285f4; 
                color: white; 
                padding: 12px 24px; 
                border-radius: 8px; 
                text-decoration: none; 
                font-weight: 500;
                display: inline-block;
            ">
                🔐 Continuar con Google
            </a>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style="text-align: center; margin-top: 2rem;">
            <h3>💼 Planes de Suscripción</h3>
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem; margin: 1rem 0;">
                <div style="background: #f8f9fa; padding: 1rem; border-radius: 10px;">
                    <h4>🆓 Gratuito</h4>
                    <p>10 consultas/día</p>
                </div>
                <div style="background: #f8f9fa; padding: 1rem; border-radius: 10px;">
                    <h4>⭐ Premium</h4>
                    <p>$9.99/mes<br>500 consultas/día</p>
                </div>
                <div style="background: #f8f9fa; padding: 1rem; border-radius: 10px;">
                    <h4>🏢 Profesional</h4>
                    <p>$24.99/mes<br>2000 consultas/día</p>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.stop()

# User is authenticated - show the main app
user = auth.get_user(st.session_state.user_id)

# Initialize database manager and ensure database is available
db_manager = DatabaseManager()
if not db_manager.ensure_database_available():
    st.error("❌ Could not initialize legal database. Please refresh the page or contact support.")
    st.stop()

# Title
st.markdown("""
<div style="text-align: center; padding: 1rem;">
    <h1>⚖️ Legalete - Asistente Legal AI</h1>
</div>
""", unsafe_allow_html=True)

# Sidebar with user info
with st.sidebar:
    st.markdown("### 👤 Usuario")
    if user:
        if user.get('profile_picture'):
            st.image(user['profile_picture'], width=60)
        st.write(f"**{user['name']}**")
        st.write(f"📧 {user['email']}")
        st.write(f"🎯 Plan: **{user['subscription_tier'].title()}**")
    
    # Rate limit info
    rate_info = auth.check_rate_limit(st.session_state.user_id)
    st.markdown("### 📊 Uso Actual")
    st.write(f"**Hoy:** {rate_info['daily_count']}/{rate_info['daily_limit']} consultas")
    st.write(f"**Esta hora:** {rate_info['hourly_count']}/{rate_info['hourly_limit']} consultas")
    
    if st.button("🚪 Cerrar Sesión"):
        auth.logout()
    
    st.markdown("---")
    st.markdown("### 🔍 Opciones de Búsqueda")
    web_search_enabled = st.checkbox(
        "🌐 Incluir búsqueda web", 
        value=False,
        help="Activa la búsqueda web para obtener información más amplia, incluyendo guías prácticas y documentos no incluidos en nuestra base de datos legal."
    )
    
    if web_search_enabled:
        st.info("🌐 **Modo Web:** Búsqueda amplia en internet")
    else:
        st.info("📚 **Modo RAG:** Base de datos legal curada")
    
    st.markdown("---")
    st.markdown("### 📊 Base de Datos")
    db_info = db_manager.get_database_info()
    st.write(f"**Versión:** {db_info['version']}")
    st.write(f"**Actualización:** {db_info['release_name']}")
    
    st.markdown("---")
    st.markdown("### 📚 Sobre Legalete")
    st.markdown("""
    **Especializado en Derecho Civil Paraguayo**
    
    - Código Civil de Paraguay
    - Código Procesal Civil (Ley N° 1337)
    
    **⚠️ AVISO:** Esta herramienta proporciona información únicamente y NO constituye asesoramiento legal.
    """)

# Initialize configuration and AI system
config = LawGlanceConfig()
llm = config.get_llm(temperature=0.2)
embeddings = config.get_embeddings()
vector_store = Chroma(persist_directory="chroma_db_intelligent", embedding_function=embeddings)

# Load all documents from the intelligent vector store to ensure consistency
docs = vector_store.get()  # This retrieves all docs: IDs, contents, metadata
# We need to convert the format for the retriever
docs_for_retriever = [
    Document(page_content=content, metadata=metadata) 
    for content, metadata in zip(docs['documents'], docs['metadatas'])
]



# Create the advanced retriever
advanced_retriever = get_advanced_retriever(docs_for_retriever, vector_store)

# Initialize the main Lawglance class with the new retriever
law = Lawglance(llm, advanced_retriever)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

if 'thread_id' not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

# Display chat messages
for message in st.session_state.messages:
    role = "user" if message["role"] == "user" else "assistant"
    with st.chat_message(role):
        st.markdown(message["content"])

# Chat input
prompt = st.chat_input("¿Tiene una pregunta legal? Trabajemos en ella juntos...")

if prompt:
    # Check rate limits
    rate_check = auth.check_rate_limit(st.session_state.user_id)
    
    if not rate_check['allowed']:
        st.error(f"🚫 {rate_check['reason']}")
        st.stop()
    
    # Display user message and add to history
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Generate AI response
    with st.spinner("🤔 Analizando su consulta legal..."):
        try:
            # Add the expert persona to the query before sending it to the AI
            expert_query = f"Como experto en derecho paraguayo, responde esta pregunta: {prompt}"
            
            if web_search_enabled:
                # Web search mode: Use LLM with web search capabilities
                result = llm.invoke(expert_query)
                # Extract content if it's a message object
                if hasattr(result, 'content'):
                    result = result.content
            else:
                # RAG mode: Use our curated legal database
                result = law.conversational(expert_query, st.session_state.thread_id)
            
            auth.log_query(st.session_state.user_id, prompt, len(result))
        except Exception as e:
            result = f"Lo siento, hubo un error procesando su consulta: {str(e)}"
    
    # Display assistant response with typing effect
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        full_response = ""
        
        for word in result.split():
            full_response += word + " "
            response_placeholder.markdown(full_response + "▌")
            time.sleep(0.02)
        
        response_placeholder.markdown(full_response)
    
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": full_response})

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #7f8c8d; font-size: 0.9rem;">
    <p>Legalete © 2024 - Asistente Legal AI para Derecho Civil Paraguayo</p>
    <p>Desarrollado con ❤️ para profesionales legales</p>
</div>
""", unsafe_allow_html=True)
