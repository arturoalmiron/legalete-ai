"""
Configuration module for LawGlance
Handles API provider selection and initialization
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings

class LawGlanceConfig:
    """Configuration manager for LawGlance"""
    
    def __init__(self):
        load_dotenv()
        self.api_provider = os.getenv('API_PROVIDER', 'openai').lower()
        
        if self.api_provider not in ['openai', 'gemini', 'kimi']:
            raise ValueError(f"Unsupported API provider: {self.api_provider}. Use 'openai', 'gemini', or 'kimi'")
    
    def get_provider(self):
        """Returns the configured API provider name."""
        return self.api_provider
    
    def get_llm(self, temperature: float = 0.9):
        """Get the language model based on configured provider"""
        if self.api_provider == 'openai':
            openai_api_key = os.getenv('OPENAI_API_KEY')
            if not openai_api_key:
                raise ValueError("OPENAI_API_KEY not found in environment variables")
            
            return ChatOpenAI(
                model='gpt-4o-mini',
                temperature=temperature,
                openai_api_key=openai_api_key
            )
        
        elif self.api_provider == 'gemini':
            google_api_key = os.getenv('GOOGLE_API_KEY')
            if not google_api_key:
                raise ValueError("GOOGLE_API_KEY not found in environment variables")
            
            return ChatGoogleGenerativeAI(
                model="gemini-2.0-flash-exp",
                temperature=temperature,
                google_api_key=google_api_key
            )
        
        elif self.api_provider == 'kimi':
            kimi_api_key = os.getenv('KIMI_API_KEY')
            kimi_base_url = os.getenv('KIMI_BASE_URL', 'https://openrouter.ai/api/v1')
            kimi_model = os.getenv('KIMI_MODEL', 'moonshotai/kimi-k2:free')
            if not kimi_api_key:
                raise ValueError("KIMI_API_KEY not found in environment variables")
            
            return ChatOpenAI(
                model=kimi_model,
                temperature=temperature,
                openai_api_key=kimi_api_key,
                openai_api_base=kimi_base_url,
                max_tokens=2000,  
                request_timeout=30,  
                default_headers={
                    "HTTP-Referer": "https://legalete.com",  
                    "X-Title": "Legalete Legal Assistant"
                }
            )
    
    def get_embeddings(self):
        """Get embeddings model based on configured provider"""
        if self.api_provider == 'openai':
            openai_api_key = os.getenv('OPENAI_API_KEY')
            if not openai_api_key:
                raise ValueError("OPENAI_API_KEY not found in environment variables")
            
            return OpenAIEmbeddings(openai_api_key=openai_api_key)
        
        elif self.api_provider == 'gemini':
            google_api_key = os.getenv('GOOGLE_API_KEY')
            if not google_api_key:
                raise ValueError("GOOGLE_API_KEY not found in environment variables")
            
            return GoogleGenerativeAIEmbeddings(
                model="models/embedding-001",
                google_api_key=google_api_key
            )
        
        elif self.api_provider == 'kimi':
            # Kimi doesn't have embeddings API, so we'll use Gemini embeddings
            # This avoids OpenAI quota issues
            google_api_key = os.getenv('GOOGLE_API_KEY')
            if not google_api_key:
                raise ValueError("GOOGLE_API_KEY not found in environment variables (required for embeddings when using Kimi)")
            
            return GoogleGenerativeAIEmbeddings(
                model="models/embedding-001",
                google_api_key=google_api_key
            )
    
    def get_provider_info(self):
        """Get information about the current provider"""
        provider_info = {
            'openai': {
                'name': 'OpenAI',
                'llm_model': 'GPT-4o-mini',
                'embedding_model': 'text-embedding-ada-002'
            },
            'gemini': {
                'name': 'Google Gemini',
                'llm_model': 'Gemini 2.0 Flash',
                'embedding_model': 'embedding-001'
            },
            'kimi': {
                'name': 'Kimi (via OpenRouter)',
                'llm_model': 'Kimi-K2 Free',
                'embedding_model': 'Gemini (fallback)'
            }
        }
        return provider_info.get(self.api_provider, {})
