#!/usr/bin/env python3
"""
Test script to verify Kimi API connection via OpenRouter
"""

import os
import requests
import json
from dotenv import load_dotenv

def test_kimi_direct():
    """Test Kimi API directly using requests (like your example)"""
    load_dotenv()
    
    api_key = os.getenv('KIMI_API_KEY')
    if not api_key:
        print("❌ KIMI_API_KEY not found in environment variables")
        return False
    
    print("🧪 Testing Kimi API via OpenRouter...")
    print(f"🔑 API Key: {api_key[:20]}...")
    
    try:
        response = requests.post(
            url="https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
                "HTTP-Referer": "https://legalete.com",  # Your site URL
                "X-Title": "Legalete",  # Your site name
            },
            data=json.dumps({
                "model": "moonshotai/kimi-k2:free",
                "messages": [
                    {
                        "role": "user",
                        "content": "¿Qué es el derecho civil? Responde en español."
                    }
                ],
            })
        )
        
        print(f"📊 Status Code: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            if 'choices' in result and len(result['choices']) > 0:
                message = result['choices'][0]['message']['content']
                print("✅ Kimi API is working!")
                print(f"📝 Response: {message[:200]}...")
                return True
            else:
                print("❌ Unexpected response format")
                print(f"Response: {response.text}")
                return False
        else:
            print(f"❌ API Error: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Connection Error: {str(e)}")
        return False

def test_kimi_langchain():
    """Test Kimi via LangChain configuration"""
    try:
        from config import LawGlanceConfig
        
        print("\n🔧 Testing Kimi via LangChain...")
        config = LawGlanceConfig()
        
        if config.api_provider != 'kimi':
            print(f"❌ API provider is {config.api_provider}, not kimi")
            return False
        
        llm = config.get_llm()
        print("✅ LangChain LLM created successfully")
        
        # Test a simple query
        response = llm.invoke("¿Qué es el derecho civil? Responde brevemente en español.")
        print(f"📝 LangChain Response: {response.content[:200]}...")
        return True
        
    except Exception as e:
        print(f"❌ LangChain Error: {str(e)}")
        return False

def main():
    print("🎯 Kimi API Testing for Legalete")
    print("=" * 50)
    
    # Test 1: Direct API call
    direct_success = test_kimi_direct()
    
    # Test 2: LangChain integration
    langchain_success = test_kimi_langchain()
    
    print("\n📋 Test Results:")
    print(f"Direct API: {'✅ PASS' if direct_success else '❌ FAIL'}")
    print(f"LangChain: {'✅ PASS' if langchain_success else '❌ FAIL'}")
    
    if direct_success and langchain_success:
        print("\n🎉 Kimi integration is working correctly!")
        print("The issue is likely with embeddings, not Kimi LLM.")
    elif direct_success and not langchain_success:
        print("\n⚠️ Kimi API works, but LangChain integration has issues.")
    else:
        print("\n❌ Kimi API connection failed. Check your API key and configuration.")

if __name__ == "__main__":
    main()
