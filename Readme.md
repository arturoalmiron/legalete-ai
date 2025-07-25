# ⚖️ Legalete - AI Legal Assistant

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-yellow.svg)](https://opensource.org/license/apache-2-0)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Google Gemini](https://img.shields.io/badge/Google%20Gemini-4285F4?logo=google&logoColor=white)](https://ai.google.dev/)

**Professional AI-powered legal assistant specialized in Paraguayan Civil Law**

Legalete is an intelligent legal research assistant designed specifically for Paraguayan legal professionals. Built with advanced AI technology and specialized in civil law, Legalete serves as your digital legal companion for accurate legal research and document analysis.

---

## 🌟 **Key Features**

### 🔍 **Specialized Legal Research**
Legalete leverages cutting-edge AI (Google Gemini) to analyze and interpret Paraguayan legal documents, providing precise and contextually relevant information for civil law matters.

### 📚 **Paraguayan Legal Database**
Access a comprehensive repository of Paraguayan legal documents, including:
- **Código Civil de Paraguay**
- **Código Procesal Civil (Ley N° 1337)**
- **Civil law procedures and regulations**
- **Legal precedents and interpretations**

### 🤖 **AI-Powered Insights**
Utilizing Google Gemini AI, Legalete provides:
- **Contextual Analysis**: Understanding nuances of Paraguayan civil law
- **Legal Precedents**: Relevant case law and judicial interpretations
- **Bilingual Support**: Responses in Spanish and English
- **Accurate Citations**: References to specific legal articles and codes

### 🔐 **Professional Authentication**
- **Google OAuth**: Secure login for legal professionals
- **Usage Tracking**: Monitor your query usage and subscription
- **Rate Limiting**: Fair usage policies with subscription tiers

---

## 💰 **Subscription Plans**

### 🆓 **Free Tier**
- 10 legal queries per day
- Access to basic civil law database
- Email support

### ⭐ **Premium - $9.99/month**
- 500 legal queries per day
- Full access to all legal documents
- Priority support
- Advanced search capabilities

### 🏢 **Professional - $24.99/month**
- 2000 legal queries per day
- All Premium features
- API access (coming soon)
- Custom document upload (coming soon)
- Team collaboration features

---

## 🚀 **Getting Started**

### 🌐 **Online Access**
Visit [Legalete Demo](https://your-deployment-url.streamlit.app) to start using the assistant immediately.

### 💻 **Local Development**

1. **Clone the Repository**
    ```bash
    git clone https://github.com/YOUR_USERNAME/legalete.git
    cd legalete
    ```

2. **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3. **Set Up Environment**
    ```bash
    cp env.example .env
    # Edit .env with your API keys
    ```

4. **Run the Application**
    ```bash
    streamlit run app_simple_auth.py
    ```

    First, let’s install uv and set up our Python project and environment
    
    MacOS/Linux:
      ``` bash 
      ```

    Windows:

      ``` bash 
      powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
      ```
    Make sure to restart your terminal afterwards to ensure that the uv command gets picked up.

3. **Install Dependencies** 📦
    ```bash
    uv sync
    ```

4. **Set Your OpenAI API Key** 🔑

   Open `.env` and add your OpenAI API key:
      ```bash
      OPENAI_API_KEY=your-api-key-here
      ```

5. **Run the Application** 🚀
    ```bash
    uv run streamlit run app.py
    ```

6. **Access the App** 🌐  
    Open your browser and visit:  
    ```bash
    http://127.0.0.1:8501
    ```

---

## 🔧 **Tools & Technologies**

| 💡 **Technology**  | 🔍 **Description**                            |
|--------------------|-----------------------------------------------|
| **LangChain**       | Framework for building language models       |
| **ChromaDB**        | Vector database for RAG implementation       |
| **Django**          | High-level Python web framework for robust apps|
| **OpenAI API**      | Powering natural language understanding      |

---

## 🌟 **Future Roadmap**

Exciting developments are planned for **LawGlance**! Here’s what’s coming next:

1.  **🤝 Smarter Together: Introducing Our Multi-Agentic Framework 🤖**
    * Imagine a team of specialized AI agents working seamlessly in the background to provide you with the most comprehensive and efficient legal insights. Our new multi-agent framework makes this a reality, boosting platform performance like never before!

2.  **🌎 Law Without Borders: Expanding Our Global Reach 🇨🇦 + More!**
    * LawGlance is going global! We're significantly expanding our legal knowledge base to include jurisdictions like Canada and beyond. Soon, you'll have access to a truly worldwide legal resource at your fingertips.

3.  **🗣️ Your Voice is the Key: Introducing Voice Interaction 🎙️**
    * Navigate and access legal information effortlessly with our new voice command feature. Simply speak your queries and let LawGlance do the rest – making legal research more intuitive and accessible.

4.  **🌍 Bridging Language Barriers: Multi-Lingual Legal Assistance 🌐**
    * We're committed to serving a global audience. LawGlance will soon offer legal assistance in multiple languages, breaking down communication barriers and making our platform truly inclusive.

5.  **🎯 Precision & Personalization: Advanced Search & Tailored Assistance 🔍**
    * Say goodbye to endless scrolling! Our enhanced search engine will pinpoint the exact legal information you need with lightning speed. Plus, enjoy personalized suggestions and assistance crafted just for you.

6.  **✍️ Draft with Confidence: Introducing Legal Document Generation 📄**
    * Need a contract or agreement? Our upcoming legal document generation feature will empower you to create essential legal documents using customizable templates and intuitive user input.

7.  **🗓️ Stay Organized, Stay Ahead: Introducing Case Management 📁**
    * Effortlessly manage your legal matters with our new case management feature. Track crucial deadlines, appointments, and important events all in one centralized location, keeping you in control.

---

## 🤝 **Contribute**

We are always looking for contributors! Whether you want to help with development, report issues, or request features, we welcome you to fork the repo and submit a pull request. Every contribution helps to make **LawGlance** better for everyone! 🚀

---

**LawGlance** is more than just an AI tool—it's a movement to democratize access to legal knowledge for everyone. Together, let’s make justice truly accessible! ✨
