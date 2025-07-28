import os
import streamlit as st
import os
from dotenv import load_dotenv
from config import LawGlanceConfig
from lawglance_main import Lawglance
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from login_ui import check_authentication, show_user_dashboard
from auth import LegaleteAuth
import uuid
LawGlanceConfig
from langchain.schema import HumanMessage
import uuid

#This page implements the streamlit UI
# Set page configuration
st.set_page_config(page_title="LawGlance", page_icon="logo/logo.png", layout="wide")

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
            background-color: #0066cc;
            color: white;
            font-size: 16px;
            border-radius: 20px;
            padding: 10px 20px;
            margin-top: 5px;
            transition: background-color 0.3s ease;
        }
        .stButton > button:hover {
            background-color: #0052a3;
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
        .chat-input-container {
            position: fixed;
            bottom: 0;
            width: 100%;
            background-color: #f0f0f0;
            padding: 20px;
            box-shadow: 0 -2px 10px rgba(0, 0, 0, 0.1);
            display: flex;
            gap: 10px;
        }
        .chat-input {
            flex-grow: 1;
        }
        .st-title {
            font-family: 'Arial', sans-serif;
            font-weight: bold;
            color: #333;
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
        .st-sidebar {
            background-color: #f9f9f9;
            padding: 20px;
        }
        .st-sidebar header {
            font-size: 20px;
            font-weight: bold;
            margin-bottom: 10px;
        }
        .st-sidebar p {
            font-size: 14px;
            color: #666;
        }
    </style>
    """
    st.markdown(custom_css, unsafe_allow_html=True)

add_custom_css()
##Below Code implementation is tha main functioanlity in building the streamlit application
# Title with Logo
logo_path = "logo/logo.png"
if os.path.exists(logo_path):
    with open(logo_path, "rb") as image_file:
        encoded_image = base64.b64encode(image_file.read()).decode()
    st.markdown(f"""
    <div class="st-title">
        <img src="data:image/png;base64,{encoded_image}" alt="LawGlance Logo" class="logo">
        <span>LawGlance - An AI Legal Assistant </span>
    </div>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
    <div class="st-title">
        <span>LawGlance - Your Legal Assistant 📖</span>
    </div>
    """, unsafe_allow_html=True)

# Initialize configuration
config = LawGlanceConfig()

# Sidebar improvements
st.sidebar.header("About LawGlance")

# Display current API provider
provider_info = config.get_provider_info()
st.sidebar.markdown(f"""
**Current AI Provider:** {provider_info.get('name', 'Unknown')}
- **LLM:** {provider_info.get('llm_model', 'Unknown')}
- **Embeddings:** {provider_info.get('embedding_model', 'Unknown')}

---

**LawGlance Civil Law Edition** - Specialized in Paraguayan Civil Law

Based on [LawGlance](https://github.com/lawglance/lawglance) (Apache 2.0)

**Legal Knowledge:**
- Código Civil de Paraguay
- Código Procesal Civil (Ley N° 1337)

---

**⚠️ IMPORTANT DISCLAIMER:**
This tool provides information only and does NOT constitute legal advice. Always consult qualified legal professionals for specific legal matters.

**Demo Version** - For evaluation purposes
""")

#random thread id for session
id = uuid.uuid4()
thread_id = str(id)

# Get LLM and embeddings from configuration
llm = config.get_llm(temperature=0.9)
embeddings = config.get_embeddings()

#Defining the vector store (using your civil law database)
vector_store = Chroma(persist_directory="chroma_db_civil_law", embedding_function=embeddings)

#Creating the instance of the class Lawglance
law = Lawglance(llm, embeddings, vector_store)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    role = "user" if message["role"] == "user" else "assistant"
    with st.chat_message(role):
        st.markdown(message["content"])

# Chat input prompt fixed at the bottom
st.markdown("<div class='chat-input-container'>", unsafe_allow_html=True)
# User Input
prompt = st.chat_input("Have a legal question? Let’s work through it.")

st.markdown("</div>", unsafe_allow_html=True)

if prompt:
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)

    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Generate answer from LLM
    query = prompt
    result = law.conversational(query, thread_id)

    # Assistant's response
    def response_generator(result):
        response = random.choice([result])
        for word in response.split():
            yield word + " "
            time.sleep(0.05)

    final_response = f"AI Legal Assistant: {result}"

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        response = "".join(list(response_generator(final_response)))
        st.markdown(response)

    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})
