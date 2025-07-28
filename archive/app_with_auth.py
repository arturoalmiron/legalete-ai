import streamlit as st
import os
import random
import time
import base64
from dotenv import load_dotenv
from config import LawGlanceConfig
from lawglance_main import Lawglance
from langchain_chroma import Chroma
from login_ui import check_authentication, show_user_dashboard
from auth import LegaleteAuth
import uuid

# Set page configuration FIRST - before any other Streamlit commands
st.set_page_config(
    page_title="Legalete - Legal AI Assistant", 
    page_icon="⚖️", 
    layout="wide"
)

# Load environment variables
load_dotenv()

# Check authentication - this will show login page if not authenticated
auth = check_authentication()

# If we get here, user is authenticated

# Custom CSS for better UI
def add_custom_css():
    """Function for a beautiful streamlit UI"""
    custom_css = """
    <style>
        body {
            font-family: 'Arial', sans-serif;
        }
        .st-chat-input {
            border-radius: 15px;
            padding: 10px;
            border: 1px solid #ddd;
            margin-bottom: 10px;
            box-shadow: 0 2px 5px rgba(0, 0, 0, 0.1);
        }
        .stButton > button {
            background-color: #1e3c72;
            color: white;
            font-size: 16px;
            border-radius: 20px;
            padding: 10px 20px;
            margin-top: 5px;
            transition: background-color 0.3s ease;
        }
        .stButton > button:hover {
            background-color: #2a5298;
        }
        .st-chat-message-assistant {
            background-color: #f7f7f7;
            border-radius: 15px;
            padding: 15px;
            margin-bottom: 15px;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
        }
        .st-chat-message-user {
            background-color: #d9f0ff;
            border-radius: 15px;
            padding: 15px;
            margin-bottom: 15px;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
        }
        .st-title {
            font-family: 'Arial', sans-serif;
            font-weight: bold;
            color: #1e3c72;
            display: flex;
            align-items: center;
            gap: 15px;
            margin-top: 20px;
            margin-bottom: 20px;
        }
        .logo {
            width: 40px;
            height: 30px;
        }
        .rate-limit-warning {
            background-color: #fff3cd;
            border: 1px solid #ffeaa7;
            border-radius: 10px;
            padding: 15px;
            margin: 10px 0;
            color: #856404;
        }
        .rate-limit-error {
            background-color: #f8d7da;
            border: 1px solid #f5c6cb;
            border-radius: 10px;
            padding: 15px;
            margin: 10px 0;
            color: #721c24;
        }
    </style>
    """
    st.markdown(custom_css, unsafe_allow_html=True)

add_custom_css()

# Title with Logo
st.markdown("""
<div class="st-title">
    <span>⚖️ Legalete - Asistente Legal AI</span>
</div>
""", unsafe_allow_html=True)

# Show user dashboard in sidebar
show_user_dashboard(auth)

# Initialize configuration
config = LawGlanceConfig()

# Sidebar improvements
st.sidebar.markdown("---")
st.sidebar.header("📚 Sobre Legalete")

# Display current API provider
provider_info = config.get_provider_info()
st.sidebar.markdown(f"""
**Proveedor de IA:** {provider_info.get('name', 'Unknown')}
- **LLM:** {provider_info.get('llm_model', 'Unknown')}
- **Embeddings:** {provider_info.get('embedding_model', 'Unknown')}

---

**Legalete Civil Law Edition** - Especializado en Derecho Civil Paraguayo

Basado en [LawGlance](https://github.com/lawglance/lawglance) (Apache 2.0)

**Conocimiento Legal:**
- Código Civil de Paraguay
- Código Procesal Civil (Ley N° 1337)

---

**⚠️ AVISO IMPORTANTE:**
Esta herramienta proporciona información únicamente y NO constituye asesoramiento legal. Siempre consulte a profesionales legales calificados para asuntos legales específicos.
""")

# Check rate limits before processing
rate_limit_info = auth.check_rate_limit(st.session_state.user_id)

if not rate_limit_info['allowed']:
    st.error(f"🚫 {rate_limit_info['reason']}")
    
    user = auth.get_user_by_id(st.session_state.user_id)
    if user and user['subscription_tier'] == 'free':
        st.markdown("""
        <div class="rate-limit-error">
            <h4>🚀 ¿Necesita más consultas?</h4>
            <p>Actualice a <strong>Premium</strong> para obtener 500 consultas por día y soporte prioritario.</p>
            <p><strong>Plan Premium:</strong> $19.99/mes</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🚀 Actualizar a Premium"):
            st.info("💳 Funcionalidad de pago próximamente disponible")
    
    st.stop()

# Warning when approaching limits
elif rate_limit_info['daily_count'] >= rate_limit_info['daily_limit'] * 0.8:
    remaining = rate_limit_info['daily_limit'] - rate_limit_info['daily_count']
    st.warning(f"⚠️ Le quedan {remaining} consultas hoy. Considere actualizar su plan.")

# Random thread id for session
if 'thread_id' not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

# Get LLM and embeddings from configuration
llm = config.get_llm(temperature=0.9)
embeddings = config.get_embeddings()

# Defining the vector store (using your civil law database)
vector_store = Chroma(persist_directory="chroma_db_civil_law", embedding_function=embeddings)

# Creating the instance of the class Lawglance
law = Lawglance(llm, embeddings, vector_store)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    role = "user" if message["role"] == "user" else "assistant"
    with st.chat_message(role):
        st.markdown(message["content"])

# User Input
prompt = st.chat_input("¿Tiene una pregunta legal? Trabajemos en ella juntos...")

if prompt:
    # Check rate limits again before processing
    rate_limit_check = auth.check_rate_limit(st.session_state.user_id)
    
    if not rate_limit_check['allowed']:
        st.error(f"🚫 {rate_limit_check['reason']}")
        st.stop()
    
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)

    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Generate answer from LLM
    with st.spinner("🤔 Analizando su consulta legal..."):
        try:
            result = law.conversational(prompt, st.session_state.thread_id)
            
            # Log the query for rate limiting
            auth.log_query(st.session_state.user_id, prompt, len(result))
            
        except Exception as e:
            st.error(f"Error procesando consulta: {str(e)}")
            result = "Lo siento, hubo un error procesando su consulta. Por favor intente nuevamente."

    # Assistant's response with typing effect
    def response_generator(result):
        for word in result.split():
            yield word + " "
            time.sleep(0.02)

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        full_response = ""
        
        for chunk in response_generator(result):
            full_response += chunk
            response_placeholder.markdown(full_response + "▌")
        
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
