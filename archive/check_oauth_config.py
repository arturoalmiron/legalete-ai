"""
OAuth Configuration Checker for Legalete
This script helps debug OAuth configuration issues
"""

import os
from dotenv import load_dotenv

def check_oauth_config():
    """Check OAuth configuration and provide debugging info"""
    load_dotenv()
    
    print("🔍 Legalete OAuth Configuration Check")
    print("=" * 50)
    
    # Check environment variables
    client_id = os.getenv("GOOGLE_CLIENT_ID", "")
    client_secret = os.getenv("GOOGLE_CLIENT_SECRET", "")
    redirect_uri = os.getenv("GOOGLE_REDIRECT_URI", "")
    
    print(f"✅ Client ID: {client_id[:20]}..." if client_id else "❌ Client ID: Missing")
    print(f"✅ Client Secret: {client_secret[:10]}..." if client_secret else "❌ Client Secret: Missing")
    print(f"✅ Redirect URI: {redirect_uri}" if redirect_uri else "❌ Redirect URI: Missing")
    
    print("\n🔧 Google Cloud Console Settings Check:")
    print("=" * 50)
    print("In your Google Cloud Console OAuth client, verify:")
    print(f"1. Authorized redirect URIs includes: {redirect_uri}")
    print("2. Application type is: Web application")
    print("3. Client ID matches your .env file")
    print("4. Client Secret matches your .env file")
    
    print("\n🚨 Common Issues:")
    print("=" * 50)
    print("• Redirect URI mismatch (most common)")
    print("• Missing 'http://' or 'https://' in redirect URI")
    print("• Extra trailing slash in redirect URI")
    print("• Wrong port number (should be 8501 for Streamlit)")
    
    print(f"\n🔗 OAuth URL that will be generated:")
    print("=" * 50)
    
    if client_id and redirect_uri:
        from urllib.parse import urlencode
        params = {
            'client_id': client_id,
            'redirect_uri': redirect_uri,
            'scope': 'openid email profile',
            'response_type': 'code',
            'access_type': 'offline',
            'prompt': 'consent'
        }
        oauth_url = f"https://accounts.google.com/o/oauth2/auth?{urlencode(params)}"
        print(f"OAuth URL: {oauth_url[:100]}...")
        
        print(f"\n✅ Expected redirect after OAuth:")
        print(f"   {redirect_uri}?code=AUTHORIZATION_CODE")
    else:
        print("❌ Cannot generate OAuth URL - missing configuration")
    
    print(f"\n🛠️  To fix 'invalid_grant' error:")
    print("=" * 50)
    print("1. Go to Google Cloud Console")
    print("2. Navigate to APIs & Services > Credentials")
    print("3. Click on your OAuth 2.0 Client ID")
    print("4. Under 'Authorized redirect URIs', ensure you have:")
    print(f"   {redirect_uri}")
    print("5. Save changes and wait a few minutes")
    print("6. Restart your Streamlit app")

if __name__ == "__main__":
    check_oauth_config()
