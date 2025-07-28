"""
Login UI Module for Legalete
Handles the authentication interface and user experience
"""

import streamlit as st
from auth import LegaleteAuth
from urllib.parse import parse_qs, urlparse

def show_login_page():
    """Display the login page with Google OAuth"""
    
    # Custom CSS for professional look
    st.markdown("""
    <style>
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
        color: white;
        margin: -1rem -1rem 2rem -1rem;
        border-radius: 0 0 20px 20px;
    }
    .login-container {
        max-width: 500px;
        margin: 2rem auto;
        padding: 2rem;
        background: white;
        border-radius: 15px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        border: 1px solid #e0e0e0;
    }
    .google-btn {
        background: #4285f4;
        color: white;
        padding: 12px 24px;
        border: none;
        border-radius: 8px;
        font-size: 16px;
        font-weight: 500;
        cursor: pointer;
        width: 100%;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 10px;
        text-decoration: none;
        margin: 1rem 0;
    }
    .google-btn:hover {
        background: #3367d6;
        text-decoration: none;
        color: white;
    }
    .feature-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
        gap: 2rem;
        margin: 3rem 0;
    }
    .feature-card {
        padding: 1.5rem;
        background: #f8f9fa;
        border-radius: 10px;
        text-align: center;
        border: 1px solid #e9ecef;
    }
    .feature-icon {
        font-size: 3rem;
        margin-bottom: 1rem;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>⚖️ Legalete</h1>
        <h3>Asistente Legal AI Especializado en Derecho Civil Paraguayo</h3>
        <p>Professional Legal AI Assistant for Paraguayan Civil Law</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Main content
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("""
        <div class="login-container">
            <h2 style="text-align: center; margin-bottom: 1.5rem; color: #2c3e50;">
                Acceso Profesional
            </h2>
            <p style="text-align: center; color: #7f8c8d; margin-bottom: 2rem;">
                Inicie sesión con su cuenta de Google para acceder a Legalete
            </p>
        """, unsafe_allow_html=True)
        
        # Google OAuth login button
        auth = LegaleteAuth()
        oauth_url = auth.get_google_oauth_url()
        
        st.markdown(f"""
        <a href="{oauth_url}" class="google-btn" target="_self">
            <svg width="20" height="20" viewBox="0 0 24 24">
                <path fill="currentColor" d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z"/>
                <path fill="currentColor" d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z"/>
                <path fill="currentColor" d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.07H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.93l2.85-2.22.81-.62z"/>
                <path fill="currentColor" d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.07l3.66 2.84c.87-2.6 3.3-4.53 6.16-4.53z"/>
            </svg>
            Continuar con Google
        </a>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <p style="text-align: center; font-size: 0.9rem; color: #95a5a6; margin-top: 1rem;">
            Al iniciar sesión, acepta nuestros 
            <a href="#" style="color: #3498db;">Términos de Servicio</a> y 
            <a href="#" style="color: #3498db;">Política de Privacidad</a>
        </p>
        </div>
        """, unsafe_allow_html=True)
    
    # Features section
    st.markdown("""
    <div class="feature-grid">
        <div class="feature-card">
            <div class="feature-icon">🏛️</div>
            <h4>Derecho Civil Paraguayo</h4>
            <p>Especializado en el Código Civil y Código Procesal Civil de Paraguay</p>
        </div>
        <div class="feature-card">
            <div class="feature-icon">🤖</div>
            <h4>IA Avanzada</h4>
            <p>Powered by Gemini AI para respuestas precisas y contextualizadas</p>
        </div>
        <div class="feature-card">
            <div class="feature-icon">🔒</div>
            <h4>Seguro y Profesional</h4>
            <p>Autenticación Google OAuth y cumplimiento de estándares legales</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Pricing tiers
    st.markdown("---")
    st.markdown("### 💼 Planes de Suscripción")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        **🆓 Plan Gratuito**
        - 10 consultas por día
        - 3 consultas por hora
        - Acceso a documentos básicos
        - Soporte por email
        """)
    
    with col2:
        st.markdown("""
        **⭐ Plan Premium - $19.99/mes**
        - 500 consultas por día
        - 50 consultas por hora
        - Todos los documentos legales
        - Soporte prioritario
        """)
    
    with col3:
        st.markdown("""
        **🏢 Plan Profesional - $49.99/mes**
        - 2000 consultas por día
        - 200 consultas por hora
        - Acceso API
        - Carga de documentos personalizados
        """)

def handle_oauth_callback():
    """Handle OAuth callback from Google"""
    # Check for authorization code in URL parameters
    query_params = st.query_params
    
    if 'code' in query_params:
        code = query_params['code']
        state = query_params.get('state', '')  # State might not be present
        
        auth = LegaleteAuth()
        
        # Exchange code for token
        with st.spinner("Autenticando con Google..."):
            token_data = auth.exchange_code_for_token(code, state)
            
            if token_data and 'access_token' in token_data:
                # Get user information
                user_info = auth.get_user_info(token_data['access_token'])
                
                if user_info:
                    # Create or update user in database
                    user_id = auth.create_or_update_user(user_info)
                    
                    if user_id:
                        # Store user session
                        st.session_state.user_id = user_id
                        st.session_state.user_info = user_info
                        st.session_state.access_token = token_data['access_token']
                        
                        st.success(f"¡Bienvenido, {user_info['name']}!")
                        st.rerun()
                    else:
                        st.error("Error al crear cuenta de usuario")
                else:
                    st.error("Error al obtener información del usuario")
            else:
                st.error("Error en la autenticación con Google")

def show_user_dashboard(auth: LegaleteAuth):
    """Show user dashboard with usage statistics"""
    if not auth.is_authenticated():
        return
    
    user = auth.get_user_by_id(st.session_state.user_id)
    if not user:
        return
    
    # User info sidebar
    with st.sidebar:
        st.markdown("---")
        st.markdown("### 👤 Usuario")
        
        if user.get('profile_picture'):
            st.image(user['profile_picture'], width=60)
        
        st.write(f"**{user['name']}**")
        st.write(f"📧 {user['email']}")
        st.write(f"🎯 Plan: **{user['subscription_tier'].title()}**")
        
        # Usage statistics
        rate_limit_info = auth.check_rate_limit(st.session_state.user_id)
        
        st.markdown("### 📊 Uso Actual")
        st.write(f"**Hoy:** {rate_limit_info.get('daily_count', 0)}/{rate_limit_info.get('daily_limit', 0)} consultas")
        st.write(f"**Esta hora:** {rate_limit_info.get('hourly_count', 0)}/{rate_limit_info.get('hourly_limit', 0)} consultas")
        
        # Progress bars
        if rate_limit_info.get('daily_limit', 0) > 0:
            daily_progress = rate_limit_info.get('daily_count', 0) / rate_limit_info.get('daily_limit', 1)
            st.progress(daily_progress)
        
        # Upgrade button for free users
        if user['subscription_tier'] == 'free':
            st.markdown("---")
            st.markdown("### 🚀 Actualizar Plan")
            if st.button("Actualizar a Premium"):
                st.info("Funcionalidad de pago próximamente disponible")
        
        # Logout button
        st.markdown("---")
        if st.button("🚪 Cerrar Sesión"):
            auth.logout()

def check_authentication():
    """Check authentication status and handle OAuth callback"""
    auth = LegaleteAuth()
    
    # Handle OAuth callback
    handle_oauth_callback()
    
    # Check if user is authenticated
    if not auth.is_authenticated():
        show_login_page()
        st.stop()
    
    return auth
