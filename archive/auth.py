"""
Google OAuth Authentication Module for Legalete
Handles user authentication, session management, and rate limiting
"""

import streamlit as st
import sqlite3
import json
import hashlib
import os
from datetime import datetime, timedelta
from typing import Optional, Dict, Any
import requests
from urllib.parse import urlencode
import secrets

class LegaleteAuth:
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
                profile_picture TEXT,
                verified_lawyer BOOLEAN DEFAULT FALSE,
                bar_association TEXT,
                country TEXT DEFAULT 'Paraguay'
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
                session_id TEXT,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        
        # Rate limiting table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS rate_limits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                date TEXT,
                hour TEXT,
                daily_count INTEGER DEFAULT 0,
                hourly_count INTEGER DEFAULT 0,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def get_google_oauth_url(self) -> str:
        """Generate Google OAuth authorization URL"""
        import os
        client_id = os.getenv("GOOGLE_CLIENT_ID", "")
        redirect_uri = os.getenv("GOOGLE_REDIRECT_URI", "http://localhost:8501")
        
        params = {
            'client_id': client_id,
            'redirect_uri': redirect_uri,
            'scope': 'openid email profile',
            'response_type': 'code',
            'access_type': 'offline',
            'prompt': 'consent'
        }
        
        # Note: State parameter removed for Streamlit compatibility
        # In production, implement proper CSRF protection
        
        return f"https://accounts.google.com/o/oauth2/auth?{urlencode(params)}"
    
    def exchange_code_for_token(self, code: str, state: str) -> Optional[Dict[str, Any]]:
        """Exchange authorization code for access token"""
        # Skip state verification for now - Streamlit session state doesn't persist across OAuth redirects
        # In production, you'd want to store state in a database or use a different approach
        # if state != st.session_state.get('oauth_state'):
        #     st.error("Invalid OAuth state parameter")
        #     return None
        
        client_id = os.getenv("GOOGLE_CLIENT_ID", "")
        client_secret = os.getenv("GOOGLE_CLIENT_SECRET", "")
        redirect_uri = os.getenv("GOOGLE_REDIRECT_URI", "http://localhost:8501")
        
        token_data = {
            'client_id': client_id,
            'client_secret': client_secret,
            'code': code,
            'grant_type': 'authorization_code',
            'redirect_uri': redirect_uri
        }
        
        try:
            response = requests.post('https://oauth2.googleapis.com/token', data=token_data)
            if response.status_code == 200:
                return response.json()
            else:
                st.error(f"Token exchange failed: {response.text}")
                return None
        except Exception as e:
            st.error(f"Token exchange error: {str(e)}")
            return None
    
    def get_user_info(self, access_token: str) -> Optional[Dict[str, Any]]:
        """Get user information from Google API"""
        try:
            headers = {'Authorization': f'Bearer {access_token}'}
            response = requests.get('https://www.googleapis.com/oauth2/v2/userinfo', headers=headers)
            
            if response.status_code == 200:
                return response.json()
            else:
                st.error(f"Failed to get user info: {response.text}")
                return None
        except Exception as e:
            st.error(f"User info error: {str(e)}")
            return None
    
    def create_or_update_user(self, user_info: Dict[str, Any]) -> Optional[int]:
        """Create new user or update existing user in database"""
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
    
    def get_user_by_id(self, user_id: int) -> Optional[Dict[str, Any]]:
        """Get user information by ID"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                SELECT id, email, name, subscription_tier, created_at, 
                       profile_picture, verified_lawyer, bar_association, country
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
                    'profile_picture': row[5],
                    'verified_lawyer': row[6],
                    'bar_association': row[7],
                    'country': row[8]
                }
            return None
            
        except Exception as e:
            st.error(f"Database error: {str(e)}")
            return None
        finally:
            conn.close()
    
    def check_rate_limit(self, user_id: int) -> Dict[str, Any]:
        """Check if user has exceeded rate limits"""
        user = self.get_user_by_id(user_id)
        if not user:
            return {'allowed': False, 'reason': 'User not found'}
        
        tier = user['subscription_tier']
        limits = self.rate_limits[tier]
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            today = datetime.now().strftime('%Y-%m-%d')
            current_hour = datetime.now().strftime('%Y-%m-%d %H')
            
            # Get or create rate limit record
            cursor.execute('''
                SELECT daily_count, hourly_count FROM rate_limits 
                WHERE user_id = ? AND date = ? AND hour = ?
            ''', (user_id, today, current_hour))
            
            row = cursor.fetchone()
            if row:
                daily_count, hourly_count = row
            else:
                # Get daily count from all hours today
                cursor.execute('''
                    SELECT SUM(daily_count) FROM rate_limits 
                    WHERE user_id = ? AND date = ?
                ''', (user_id, today))
                daily_result = cursor.fetchone()
                daily_count = daily_result[0] if daily_result[0] else 0
                hourly_count = 0
            
            # Check limits
            if daily_count >= limits['daily']:
                return {
                    'allowed': False,
                    'reason': f'Daily limit exceeded ({limits["daily"]} queries/day)',
                    'daily_count': daily_count,
                    'hourly_count': hourly_count,
                    'daily_limit': limits['daily'],
                    'hourly_limit': limits['hourly']
                }
            
            if hourly_count >= limits['hourly']:
                return {
                    'allowed': False,
                    'reason': f'Hourly limit exceeded ({limits["hourly"]} queries/hour)',
                    'daily_count': daily_count,
                    'hourly_count': hourly_count,
                    'daily_limit': limits['daily'],
                    'hourly_limit': limits['hourly']
                }
            
            return {
                'allowed': True,
                'daily_count': daily_count,
                'hourly_count': hourly_count,
                'daily_limit': limits['daily'],
                'hourly_limit': limits['hourly']
            }
            
        except Exception as e:
            st.error(f"Rate limit check error: {str(e)}")
            return {'allowed': False, 'reason': 'Database error'}
        finally:
            conn.close()
    
    def log_query(self, user_id: int, query_text: str, response_length: int):
        """Log user query and update rate limits"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            # Log the query
            cursor.execute('''
                INSERT INTO usage_logs (user_id, query_text, response_length, session_id)
                VALUES (?, ?, ?, ?)
            ''', (user_id, query_text, response_length, st.session_state.get('session_id', '')))
            
            # Update rate limits
            today = datetime.now().strftime('%Y-%m-%d')
            current_hour = datetime.now().strftime('%Y-%m-%d %H')
            
            cursor.execute('''
                INSERT OR REPLACE INTO rate_limits (user_id, date, hour, daily_count, hourly_count)
                VALUES (
                    ?, ?, ?, 
                    COALESCE((SELECT daily_count FROM rate_limits WHERE user_id = ? AND date = ? AND hour = ?), 0) + 1,
                    COALESCE((SELECT hourly_count FROM rate_limits WHERE user_id = ? AND date = ? AND hour = ?), 0) + 1
                )
            ''', (user_id, today, current_hour, user_id, today, current_hour, user_id, today, current_hour))
            
            conn.commit()
            
        except Exception as e:
            st.error(f"Query logging error: {str(e)}")
        finally:
            conn.close()
    
    def is_authenticated(self) -> bool:
        """Check if user is currently authenticated"""
        return 'user_id' in st.session_state and st.session_state.user_id is not None
    
    def logout(self):
        """Log out the current user"""
        keys_to_remove = ['user_id', 'user_info', 'oauth_state', 'access_token']
        for key in keys_to_remove:
            if key in st.session_state:
                del st.session_state[key]
        st.rerun()
