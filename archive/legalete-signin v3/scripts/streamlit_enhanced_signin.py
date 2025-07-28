import streamlit as st

# Configure page
st.set_page_config(
    page_title="Legalete - Asistente Legal AI",
    page_icon="⚖️",
    layout="wide"
)

# Enhanced CSS with all improvements
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

.main {
    background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%);
    font-family: 'Inter', sans-serif;
}

.main-header {
    text-align: center;
    background: linear-gradient(135deg, #f8fafc 0%, #dbeafe 100%);
    padding: 3rem 2rem;
    border-radius: 16px;
    margin-bottom: 3rem;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
}

.logo-container {
    display: flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 2rem;
}

.logo-icon {
    background: linear-gradient(135deg, #1e40af 0%, #3b82f6 100%);
    padding: 1rem;
    border-radius: 16px;
    margin-right: 1.5rem;
    box-shadow: 0 8px 16px rgba(30, 64, 175, 0.3);
}

.main-title {
    font-size: 3.5rem;
    font-weight: 800;
    color: #1e40af;
    margin: 0;
    padding: 0 1rem;
    display: inline-block;
    width: auto;
}

.subtitle {
    font-size: 1.8rem;
    font-weight: 600;
    color: #374151;
    margin: 1rem 0;
    line-height: 1.4;
}

.description {
    font-size: 1.2rem;
    color: #6b7280;
    font-weight: 500;
}

.signin-card {
    background: rgba(255, 255, 255, 0.9);
    backdrop-filter: blur(10px);
    border-radius: 16px;
    box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
    padding: 2.5rem;
    margin: 2rem auto;
    max-width: 500px;
    transition: all 0.3s ease;
    border: 1px solid rgba(255, 255, 255, 0.2);
}

.signin-card:hover {
    transform: translateY(-8px);
    box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.15);
}

.signin-title {
    font-size: 2rem;
    font-weight: 700;
    color: #1f2937;
    text-align: center;
    margin-bottom: 1rem;
}

.signin-description {
    font-size: 1.1rem;
    color: #6b7280;
    text-align: center;
    margin-bottom: 2rem;
    line-height: 1.6;
}

.google-button {
    background: linear-gradient(135deg, #1e40af 0%, #3b82f6 100%);
    color: white;
    border: none;
    padding: 1rem 2rem;
    border-radius: 12px;
    font-size: 1.1rem;
    font-weight: 600;
    width: 100%;
    cursor: pointer;
    transition: all 0.3s ease;
    box-shadow: 0 4px 14px 0 rgba(30, 64, 175, 0.3);
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 0.75rem;
}

.google-button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px 0 rgba(30, 64, 175, 0.4);
    background: linear-gradient(135deg, #1d4ed8 0%, #2563eb 100%);
}

.plans-section {
    margin-top: 4rem;
    text-align: center;
}

.plans-header {
    display: flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 1.5rem;
}

.plans-icon {
    background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
    padding: 0.75rem;
    border-radius: 12px;
    margin-right: 0.75rem;
}

.plans-title {
    font-size: 2.2rem;
    font-weight: 700;
    color: #1f2937;
}

.plans-subtitle {
    font-size: 1.1rem;
    color: #6b7280;
    margin-bottom: 3rem;
}

.pricing-card {
    background: rgba(255, 255, 255, 0.95);
    backdrop-filter: blur(10px);
    border-radius: 16px;
    box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
    padding: 2rem;
    margin: 1rem;
    transition: all 0.3s ease;
    border: 2px solid transparent;
    position: relative;
    height: 100%;
}

.pricing-card:hover {
    transform: translateY(-8px);
    box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.15);
}

.pricing-card.popular {
    border-color: #3b82f6;
    transform: scale(1.05);
    box-shadow: 0 20px 25px -5px rgba(59, 130, 246, 0.2);
}

.pricing-card.popular:hover {
    transform: scale(1.05) translateY(-8px);
}

.popular-badge {
    position: absolute;
    top: -12px;
    left: 50%;
    transform: translateX(-50%);
    background: linear-gradient(135deg, #1e40af 0%, #3b82f6 100%);
    color: white;
    padding: 0.5rem 1.5rem;
    border-radius: 20px;
    font-size: 0.85rem;
    font-weight: 600;
    box-shadow: 0 4px 12px rgba(30, 64, 175, 0.4);
}

.plan-icon {
    width: 48px;
    height: 48px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 0 auto 1rem;
    font-size: 1.5rem;
}

.plan-name {
    font-size: 1.5rem;
    font-weight: 700;
    color: #1f2937;
    margin-bottom: 0.5rem;
}

.plan-queries {
    color: #6b7280;
    font-size: 1rem;
    margin-bottom: 1.5rem;
}

.plan-price {
    font-size: 2.5rem;
    font-weight: 800;
    color: #1f2937;
    margin-bottom: 1.5rem;
}

.plan-price.premium {
    color: #1e40af;
}

.plan-features {
    text-align: left;
    margin-bottom: 2rem;
}

.feature-item {
    display: flex;
    align-items: center;
    margin-bottom: 0.75rem;
    color: #6b7280;
}

.feature-check {
    color: #10b981;
    margin-right: 0.5rem;
    font-weight: bold;
}

.plan-button {
    width: 100%;
    padding: 0.75rem 1.5rem;
    border-radius: 12px;
    font-weight: 600;
    font-size: 1rem;
    cursor: pointer;
    transition: all 0.3s ease;
    border: 2px solid transparent;
}

.plan-button.primary {
    background: linear-gradient(135deg, #1e40af 0%, #3b82f6 100%);
    color: white;
    box-shadow: 0 4px 14px rgba(30, 64, 175, 0.3);
}

.plan-button.primary:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(30, 64, 175, 0.4);
}

.plan-button.secondary {
    background: transparent;
    color: #374151;
    border-color: #d1d5db;
}

.plan-button.secondary:hover {
    background: #f9fafb;
    border-color: #9ca3af;
}

.footer {
    text-align: center;
    margin-top: 5rem;
    color: #6b7280;
}

.footer-card {
    background: rgba(255, 255, 255, 0.6);
    backdrop-filter: blur(10px);
    border-radius: 12px;
    padding: 1.5rem;
    max-width: 400px;
    margin: 0 auto;
}
</style>
""", unsafe_allow_html=True)

# Main header with enhanced styling
st.markdown("""
<div class="main-header">
    <div class="logo-container">
        <div class="logo-icon">⚖️</div>
        <h1 class="main-title">Legalete</h1>
    </div>
    <h2 class="subtitle">Asistente Legal AI Especializado en Derecho Civil Paraguayo</h2>
    <p class="description">Professional Legal AI Assistant for Paraguayan Civil Law</p>
</div>
""", unsafe_allow_html=True)

# Enhanced sign-in card
st.markdown("""
<div class="signin-card">
    <h3 class="signin-title">Acceso Profesional</h3>
    <p class="signin-description">Inicie sesión con su cuenta de Google para acceder a Legalete</p>
    <button class="google-button">
        🔍 Continuar con Google
    </button>
</div>
""", unsafe_allow_html=True)

# Enhanced subscription plans
st.markdown("""
<div class="plans-section">
    <div class="plans-header">
        <div class="plans-icon">💼</div>
        <h3 class="plans-title">Planes de Suscripción</h3>
    </div>
    <p class="plans-subtitle">Elija el plan que mejor se adapte a sus necesidades profesionales</p>
</div>
""", unsafe_allow_html=True)

# Create three columns for pricing cards
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="pricing-card">
        <div class="plan-icon" style="background: #f1f5f9;">✓</div>
        <div style="background: #f1f5f9; color: #64748b; padding: 0.25rem 1rem; border-radius: 20px; display: inline-block; margin-bottom: 1rem; font-size: 0.8rem; font-weight: 600;">GRATUITO</div>
        <h4 class="plan-name">Plan Básico</h4>
        <p class="plan-queries">10 consultas/día</p>
        <div class="plan-price">$0<span style="font-size: 1rem; color: #6b7280;">/mes</span></div>
        <div class="plan-features">
            <div class="feature-item"><span class="feature-check">✓</span> Consultas básicas</div>
            <div class="feature-item"><span class="feature-check">✓</span> Soporte por email</div>
        </div>
        <button class="plan-button secondary">Comenzar Gratis</button>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="pricing-card popular">
        <div class="popular-badge">⭐ MÁS POPULAR</div>
        <div class="plan-icon" style="background: linear-gradient(135deg, #3b82f6 0%, #1e40af 100%); color: white;">⚡</div>
        <h4 class="plan-name">Premium</h4>
        <p class="plan-queries">500 consultas/día</p>
        <div class="plan-price premium">$19.99<span style="font-size: 1rem; color: #6b7280;">/mes</span></div>
        <div class="plan-features">
            <div class="feature-item"><span class="feature-check">✓</span> Consultas avanzadas</div>
            <div class="feature-item"><span class="feature-check">✓</span> Soporte prioritario</div>
            <div class="feature-item"><span class="feature-check">✓</span> Análisis de documentos</div>
        </div>
        <button class="plan-button primary">Elegir Premium</button>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="pricing-card">
        <div class="plan-icon" style="background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%); color: white;">👑</div>
        <div style="background: transparent; color: #d97706; padding: 0.25rem 1rem; border-radius: 20px; display: inline-block; margin-bottom: 1rem; font-size: 0.8rem; font-weight: 600; border: 2px solid #fbbf24;">PROFESIONAL</div>
        <h4 class="plan-name">Plan Empresarial</h4>
        <p class="plan-queries">2000 consultas/día</p>
        <div class="plan-price">$49.99<span style="font-size: 1rem; color: #6b7280;">/mes</span></div>
        <div class="plan-features">
            <div class="feature-item"><span class="feature-check">✓</span> Consultas ilimitadas</div>
            <div class="feature-item"><span class="feature-check">✓</span> Soporte 24/7</div>
            <div class="feature-item"><span class="feature-check">✓</span> API personalizada</div>
        </div>
        <button class="plan-button secondary" style="border-color: #fbbf24; color: #d97706;">Elegir Profesional</button>
    </div>
    """, unsafe_allow_html=True)

# Enhanced footer
st.markdown("""
<div class="footer">
    <div class="footer-card">
        <p style="font-weight: 500;">© 2024 Legalete. Todos los derechos reservados.</p>
        <p style="font-size: 0.9rem; margin-top: 0.5rem;">Desarrollado con tecnología de vanguardia para profesionales del derecho</p>
    </div>
</div>
""", unsafe_allow_html=True)
