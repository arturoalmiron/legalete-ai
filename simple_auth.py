"""
Simplified Google OAuth Authentication for Legalete
Uses a more straightforward approach that works better with Streamlit
"""

import streamlit as st
import requests
import os
from urllib.parse import urlencode, parse_qs, urlparse
import sqlite3
from datetime import datetime
from typing import Optional, Dict, Any

class SimpleAuth:
    def __init__(self, db_path: str = "legalete_users.db"):
        self.db_path = db_path
        self.init_database()
        
        # Rate limiting tiers
        self.rate_limits = {
            'free': {'daily': 10, 'hourly': 3},
            'premium': {'daily': 500, 'hourly': 50},
            'professional': {'daily': 2000, 'hourly': 200}
        }
    
    def init_database(self):
        """Initialize SQLite database for users and usage tracking"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                google_id TEXT UNIQUE,
                subscription_tier TEXT DEFAULT 'free',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_login TIMESTAMP,
                profile_picture TEXT
            )
        ''')
        
        # Usage tracking table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS usage_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                query_text TEXT,
                response_length INTEGER,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def get_auth_url(self) -> str:
        """Generate Google OAuth URL"""
        client_id = os.getenv('GOOGLE_CLIENT_ID')
        redirect_uri = os.getenv('GOOGLE_REDIRECT_URI', 'http://localhost:8501')
        
        params = {
            'client_id': client_id,
            'redirect_uri': redirect_uri,
            'scope': 'openid email profile',
            'response_type': 'code',
            'access_type': 'offline'
        }
        
        return f"https://accounts.google.com/o/oauth2/auth?{urlencode(params)}"
    
    def handle_callback(self) -> bool:
        """Handle OAuth callback and authenticate user"""
        # If user is already authenticated, no need to handle callback again
        if self.is_authenticated():
            return True
            
        query_params = st.query_params
        
        if 'code' not in query_params:
            return False
        
        code = query_params['code']
        
        # Exchange code for token
        token_data = self.exchange_code_for_token(code)
        if not token_data:
            st.error("Error obteniendo token de acceso")
            return False
        
        # Get user info
        user_info = self.get_user_info(token_data.get('access_token'))
        if not user_info:
            st.error("Error obteniendo información del usuario")
            return False
        
        # Create or update user
        user_id = self.create_or_update_user(user_info)
        if not user_id:
            st.error("Error creando cuenta de usuario")
            return False
        
        # Store in session
        st.session_state.user_id = user_id
        st.session_state.user_info = user_info
        st.session_state.authenticated = True
        
        # Clear query params and rerun
        st.query_params.clear()
        st.rerun()
        
        return True
    
    def exchange_code_for_token(self, code: str) -> Optional[Dict[str, Any]]:
        """Exchange authorization code for access token"""
        client_id = os.getenv('GOOGLE_CLIENT_ID')
        client_secret = os.getenv('GOOGLE_CLIENT_SECRET')
        redirect_uri = os.getenv('GOOGLE_REDIRECT_URI', 'http://localhost:8501')
        
        data = {
            'client_id': client_id,
            'client_secret': client_secret,
            'code': code,
            'grant_type': 'authorization_code',
            'redirect_uri': redirect_uri
        }
        
        headers = {
            'Content-Type': 'application/x-www-form-urlencoded',
            'Accept': 'application/json'
        }
        
        try:
            response = requests.post(
                'https://oauth2.googleapis.com/token',
                data=data,
                headers={'Accept': 'application/json'},
                timeout=10
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                st.error(f"Token exchange failed: {response.status_code} - {response.text}")
                return None
                
        except Exception as e:
            st.error(f"Error in token exchange: {str(e)}")
            return None
    
    def get_user_info(self, access_token: str) -> Optional[Dict[str, Any]]:
        """Get user information from Google"""
        headers = {'Authorization': f'Bearer {access_token}'}
        
        try:
            response = requests.get(
                'https://www.googleapis.com/oauth2/v2/userinfo',
                headers=headers,
                timeout=10
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                st.error(f"Failed to get user info: {response.status_code}")
                return None
                
        except Exception as e:
            st.error(f"Error getting user info: {str(e)}")
            return None
    
    def create_or_update_user(self, user_info: Dict[str, Any]) -> Optional[int]:
        """Create or update user in database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            # Check if user exists
            cursor.execute('SELECT id FROM users WHERE email = ?', (user_info['email'],))
            existing_user = cursor.fetchone()
            
            if existing_user:
                # Update existing user
                user_id = existing_user[0]
                cursor.execute('''
                    UPDATE users 
                    SET name = ?, google_id = ?, last_login = ?, profile_picture = ?
                    WHERE id = ?
                ''', (
                    user_info['name'],
                    user_info['id'],
                    datetime.now(),
                    user_info.get('picture', ''),
                    user_id
                ))
            else:
                # Create new user
                cursor.execute('''
                    INSERT INTO users (email, name, google_id, last_login, profile_picture)
                    VALUES (?, ?, ?, ?, ?)
                ''', (
                    user_info['email'],
                    user_info['name'],
                    user_info['id'],
                    datetime.now(),
                    user_info.get('picture', '')
                ))
                user_id = cursor.lastrowid
            
            conn.commit()
            return user_id
            
        except Exception as e:
            st.error(f"Database error: {str(e)}")
            return None
        finally:
            conn.close()
    
    def is_authenticated(self) -> bool:
        """Check if user is authenticated"""
        return st.session_state.get('authenticated', False) and st.session_state.get('user_id') is not None
    
    def get_user(self, user_id: int) -> Optional[Dict[str, Any]]:
        """Get user by ID"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                SELECT id, email, name, subscription_tier, created_at, profile_picture
                FROM users WHERE id = ?
            ''', (user_id,))
            
            row = cursor.fetchone()
            if row:
                return {
                    'id': row[0],
                    'email': row[1],
                    'name': row[2],
                    'subscription_tier': row[3],
                    'created_at': row[4],
                    'profile_picture': row[5]
                }
            return None
            
        except Exception as e:
            st.error(f"Database error: {str(e)}")
            return None
        finally:
            conn.close()
    
    def check_rate_limit(self, user_id: int) -> Dict[str, Any]:
        """Simple rate limit check - for demo purposes"""
        user = self.get_user(user_id)
        if not user:
            return {'allowed': False, 'reason': 'User not found'}
        
        # For demo, allow all queries
        return {
            'allowed': True,
            'daily_count': 0,
            'hourly_count': 0,
            'daily_limit': self.rate_limits[user['subscription_tier']]['daily'],
            'hourly_limit': self.rate_limits[user['subscription_tier']]['hourly']
        }
    
    def log_query(self, user_id: int, query_text: str, response_length: int):
        """Log user query"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO usage_logs (user_id, query_text, response_length)
                VALUES (?, ?, ?)
            ''', (user_id, query_text, response_length))
            conn.commit()
        except Exception as e:
            st.error(f"Query logging error: {str(e)}")
        finally:
            conn.close()
    
    def logout(self):
        """Logout user"""
        keys_to_remove = ['user_id', 'user_info', 'authenticated']
        for key in keys_to_remove:
            if key in st.session_state:
                del st.session_state[key]
        st.rerun()
