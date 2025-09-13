import streamlit as st
import requests
import urllib.parse

# Page configuration
st.set_page_config(
    page_title="Wonderplanner - AI Trip Planner",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Enhanced Liquid Glass Design CSS
st.markdown(
    """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&display=swap');
    
    /* Global Reset and Base Styles */
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }
    
    /* Root variables for consistent theming */
    :root {
        --primary-glass: rgba(255, 255, 255, 0.12);
        --secondary-glass: rgba(255, 255, 255, 0.08);
        --border-glass: rgba(255, 255, 255, 0.18);
        --hover-glass: rgba(255, 255, 255, 0.2);
        --text-primary: #ffffff;
        --text-secondary: rgba(255, 255, 255, 0.85);
        --text-muted: rgba(255, 255, 255, 0.6);
        --shadow-light: 0 8px 32px rgba(0, 0, 0, 0.12);
        --shadow-medium: 0 16px 64px rgba(0, 0, 0, 0.16);
        --shadow-heavy: 0 24px 96px rgba(0, 0, 0, 0.2);
        --blur-light: blur(12px);
        --blur-medium: blur(20px);
        --blur-heavy: blur(32px);
    }
    
    /* Enhanced Main App Background */
    .stApp {
        background: linear-gradient(135deg, 
            #667eea 0%, 
            #764ba2 20%, 
            #f093fb 40%, 
            #f5576c 60%, 
            #4facfe 80%, 
            #00f2fe 100%
        );
        background-size: 400% 400%;
        animation: gradientFlow 25s ease infinite;
        min-height: 100vh;
        position: relative;
        overflow-x: hidden;
    }
    
    /* Enhanced Animated Background with Multiple Layers */
    .stApp::before {
        content: '';
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: 
            radial-gradient(circle at 20% 80%, rgba(120, 119, 198, 0.4) 0%, transparent 60%),
            radial-gradient(circle at 80% 20%, rgba(255, 119, 198, 0.35) 0%, transparent 55%),
            radial-gradient(circle at 40% 40%, rgba(120, 219, 255, 0.3) 0%, transparent 50%),
            radial-gradient(circle at 60% 70%, rgba(255, 165, 0, 0.25) 0%, transparent 45%);
        animation: float 20s ease-in-out infinite;
        z-index: -1;
    }
    
    /* Subtle noise texture overlay */
    .stApp::after {
        content: '';
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noiseFilter'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noiseFilter)' opacity='0.03'/%3E%3C/svg%3E");
        z-index: -1;
    }
    
    @keyframes gradientFlow {
        0% { background-position: 0% 50%; }
        25% { background-position: 100% 50%; }
        50% { background-position: 100% 100%; }
        75% { background-position: 0% 100%; }
        100% { background-position: 0% 50%; }
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0px) rotate(0deg) scale(1); }
        25% { transform: translateY(-20px) rotate(1deg) scale(1.02); }
        50% { transform: translateY(10px) rotate(0deg) scale(0.98); }
        75% { transform: translateY(-15px) rotate(-1deg) scale(1.01); }
    }
    
    /* Container Styles with Better Spacing */
    .main .block-container {
        padding: 2rem 1rem;
        max-width: 1200px;
    }
    
    /* Enhanced Hero Section */
    .hero-container {
        position: relative;
        padding: 3rem 0 4rem 0;
        text-align: center;
        overflow: hidden;
    }
    
    .hero-title {
        font-family: 'Space Grotesk', sans-serif;
        font-size: clamp(3.5rem, 8vw, 7rem);
        font-weight: 800;
        color: var(--text-primary);
        margin-bottom: 1.5rem;
        text-shadow: 
            0 4px 20px rgba(0,0,0,0.3),
            0 2px 8px rgba(0,0,0,0.2);
        position: relative;
        z-index: 2;
        letter-spacing: -0.02em;
        line-height: 0.9;
        background: linear-gradient(135deg, #ffffff 0%, rgba(255,255,255,0.8) 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        animation: titleGlow 3s ease-in-out infinite alternate;
    }
    
    @keyframes titleGlow {
        0% { text-shadow: 0 4px 20px rgba(0,0,0,0.3), 0 2px 8px rgba(0,0,0,0.2); }
        100% { text-shadow: 0 6px 30px rgba(255,255,255,0.3), 0 2px 8px rgba(0,0,0,0.2); }
    }
    
    .hero-subtitle {
        font-family: 'Inter', sans-serif;
        font-size: clamp(1.1rem, 2.5vw, 1.4rem);
        font-weight: 400;
        color: var(--text-secondary);
        margin-bottom: 3rem;
        animation: fadeInUp 1s ease-out 0.5s both;
        text-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    
    /* Enhanced AI Badge */
    .ai-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.75rem;
        background: var(--primary-glass);
        backdrop-filter: var(--blur-medium);
        border: 1px solid var(--border-glass);
        border-radius: 60px;
        padding: 1rem 2.5rem;
        color: var(--text-primary);
        font-family: 'Inter', sans-serif;
        font-weight: 600;
        font-size: 1rem;
        margin-bottom: 2rem;
        animation: slideInDown 1s ease-out 0.3s both;
        box-shadow: var(--shadow-light);
        position: relative;
        overflow: hidden;
    }
    
    .ai-badge::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.1), transparent);
        animation: shimmer 4s infinite;
    }
    
    /* Enhanced Glass Form */
    .glass-form {
        background: var(--primary-glass);
        backdrop-filter: var(--blur-medium);
        border: 1px solid var(--border-glass);
        border-radius: 32px;
        padding: 3rem;
        margin: 0 auto 3rem auto;
        animation: slideInUp 1s ease-out 0.8s both;
        position: relative;
        box-shadow: var(--shadow-medium);
        max-width: 800px;
    }
    
    .glass-form::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 1px;
        background: linear-gradient(90deg, 
            transparent, 
            rgba(255,255,255,0.6), 
            transparent
        );
        border-radius: 32px 32px 0 0;
    }
    
    @keyframes shimmer {
        0% { left: -100%; }
        100% { left: 100%; }
    }
    
    .form-title {
        font-family: 'Space Grotesk', sans-serif;
        font-size: clamp(1.8rem, 4vw, 2.2rem);
        font-weight: 700;
        color: var(--text-primary);
        text-align: center;
        margin-bottom: 2.5rem;
        text-shadow: 0 2px 12px rgba(0,0,0,0.2);
        position: relative;
    }
    
    .form-title::after {
        content: '';
        position: absolute;
        bottom: -10px;
        left: 50%;
        transform: translateX(-50%);
        width: 60px;
        height: 2px;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.6), transparent);
        border-radius: 2px;
    }
    
    /* Enhanced Form Grid */
    .form-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
        gap: 2rem;
        margin-bottom: 2.5rem;
    }
    
    /* Enhanced Input Groups */
    .input-group {
        position: relative;
        margin-bottom: 1.5rem;
    }
    
    .input-label {
        font-family: 'Inter', sans-serif;
        font-size: 1rem;
        font-weight: 600;
        color: var(--text-secondary);
        margin-bottom: 0.8rem;
        display: block;
        text-shadow: 0 1px 3px rgba(0,0,0,0.2);
        position: relative;
    }
    
    /* Enhanced Input Styling with Better Glassmorphism */
    .stTextInput > div > div > input,
    .stDateInput > div > div > input,
    .stNumberInput > div > div > input {
        background: var(--primary-glass) !important;
        backdrop-filter: var(--blur-light) !important;
        border: 1.5px solid var(--border-glass) !important;
        border-radius: 20px !important;
        padding: 1.2rem 1.8rem !important;
        font-family: 'Inter', sans-serif !important;
        font-size: 1rem !important;
        font-weight: 500 !important;
        color: var(--text-primary) !important;
        transition: all 0.3s cubic-bezier(0.25, 0.46, 0.45, 0.94) !important;
        box-shadow: var(--shadow-light) !important;
        position: relative !important;
    }
    
    .stTextInput > div > div > input::placeholder,
    .stDateInput > div > div > input::placeholder,
    .stNumberInput > div > div > input::placeholder {
        color: var(--text-muted) !important;
        font-weight: 400 !important;
    }
    
    .stTextInput > div > div > input:focus,
    .stDateInput > div > div > input:focus,
    .stNumberInput > div > div > input:focus {
        background: var(--hover-glass) !important;
        border-color: rgba(255,255,255,0.4) !important;
        box-shadow: 
            var(--shadow-medium),
            0 0 0 4px rgba(255,255,255,0.1),
            inset 0 1px 0 rgba(255,255,255,0.1) !important;
        transform: translateY(-2px) scale(1.02) !important;
        outline: none !important;
    }
    
    /* Enhanced Button with Improved Glass Effect */
    .stButton > button {
        background: linear-gradient(135deg, 
            var(--hover-glass) 0%, 
            var(--primary-glass) 50%, 
            rgba(255,255,255,0.08) 100%
        ) !important;
        backdrop-filter: var(--blur-medium) !important;
        border: 1.5px solid var(--border-glass) !important;
        border-radius: 24px !important;
        padding: 1.4rem 3rem !important;
        font-family: 'Inter', sans-serif !important;
        font-size: 1.2rem !important;
        font-weight: 700 !important;
        color: var(--text-primary) !important;
        transition: all 0.4s cubic-bezier(0.25, 0.46, 0.45, 0.94) !important;
        box-shadow: 
            var(--shadow-medium),
            inset 0 1px 0 rgba(255,255,255,0.2),
            inset 0 -1px 0 rgba(0,0,0,0.1) !important;
        width: 100% !important;
        position: relative !important;
        overflow: hidden !important;
        text-shadow: 0 1px 2px rgba(0,0,0,0.1) !important;
    }
    
    .stButton > button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, 
            transparent, 
            rgba(255,255,255,0.3), 
            transparent
        );
        transition: left 0.8s cubic-bezier(0.25, 0.46, 0.45, 0.94);
    }
    
    .stButton > button:hover::before {
        left: 100%;
    }
    
    .stButton > button:hover {
        transform: translateY(-4px) scale(1.02) !important;
        box-shadow: 
            var(--shadow-heavy),
            inset 0 1px 0 rgba(255,255,255,0.3),
            inset 0 -1px 0 rgba(0,0,0,0.1) !important;
        background: linear-gradient(135deg, 
            rgba(255,255,255,0.25) 0%, 
            var(--hover-glass) 50%, 
            rgba(255,255,255,0.12) 100%
        ) !important;
        border-color: rgba(255,255,255,0.3) !important;
    }
    
    .stButton > button:active {
        transform: translateY(-1px) scale(0.98) !important;
    }
    
    /* Enhanced Results Cards */
    .results-container {
        margin: 2rem 0;
        max-width: 1000px;
        margin-left: auto;
        margin-right: auto;
    }
    
    .glass-card {
        background: var(--primary-glass);
        backdrop-filter: var(--blur-medium);
        border: 1px solid var(--border-glass);
        border-radius: 28px;
        margin-bottom: 2rem;
        box-shadow: var(--shadow-medium);
        overflow: hidden;
        animation: slideInUp 0.8s ease-out;
        position: relative;
        transition: all 0.3s ease;
    }
    
    .glass-card:hover {
        transform: translateY(-4px);
        box-shadow: var(--shadow-heavy);
        border-color: rgba(255,255,255,0.25);
    }
    
    .glass-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 1px;
        background: linear-gradient(90deg, 
            transparent, 
            rgba(255,255,255,0.6), 
            transparent
        );
    }
    
    .card-content {
        padding: 2.5rem;
        font-family: 'Inter', sans-serif;
        line-height: 1.7;
        color: var(--text-secondary);
    }
    
    .card-content h3 {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.8rem;
        font-weight: 700;
        color: var(--text-primary);
        margin-bottom: 1.5rem;
        text-shadow: 0 2px 10px rgba(0,0,0,0.1);
    }
    
    /* Enhanced Button Grid */
    .button-grid {
        display: flex;
        justify-content: center;
        gap: 1rem;
        margin: 2rem 0;
        flex-wrap: wrap;
    }
    
    /* Enhanced Glass Buttons */
    .glass-button {
        background: var(--secondary-glass);
        backdrop-filter: var(--blur-light);
        border: 1px solid var(--border-glass);
        border-radius: 16px;
        padding: 1rem 1.5rem;
        font-family: 'Inter', sans-serif;
        font-size: 0.95rem;
        font-weight: 600;
        color: var(--text-primary);
        text-decoration: none;
        text-align: center;
        transition: all 0.3s cubic-bezier(0.25, 0.46, 0.45, 0.94);
        box-shadow: var(--shadow-light);
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        position: relative;
        overflow: hidden;
        min-width: 130px;
        justify-content: center;
        text-shadow: 0 1px 2px rgba(0,0,0,0.1);
    }
    
    .glass-button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, 
            transparent, 
            rgba(255,255,255,0.15), 
            transparent
        );
        transition: left 0.6s ease;
    }
    
    .glass-button:hover::before {
        left: 100%;
    }
    
    .glass-button:hover {
        transform: translateY(-3px) scale(1.05);
        box-shadow: var(--shadow-medium);
        background: var(--hover-glass);
        color: var(--text-primary);
        text-decoration: none;
        border-color: rgba(255,255,255,0.3);
    }
    
    /* Enhanced Loading Animation */
    .loading-container {
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        padding: 4rem;
        gap: 2rem;
    }
    
    .glass-spinner {
        width: 70px;
        height: 70px;
        border: 4px solid var(--secondary-glass);
        border-top: 4px solid var(--text-primary);
        border-radius: 50%;
        animation: spin 1.2s cubic-bezier(0.68, -0.55, 0.265, 1.55) infinite;
        backdrop-filter: var(--blur-light);
        box-shadow: var(--shadow-light);
    }
    
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    .loading-text {
        font-family: 'Inter', sans-serif;
        font-size: 1.2rem;
        font-weight: 500;
        color: var(--text-secondary);
        text-align: center;
        animation: pulse 2s ease-in-out infinite;
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 0.8; }
        50% { opacity: 1; }
    }
    
    /* Enhanced Success Message */
    .success-glass {
        background: linear-gradient(135deg, 
            rgba(34, 197, 94, 0.2) 0%, 
            rgba(34, 197, 94, 0.1) 100%
        );
        backdrop-filter: var(--blur-medium);
        border: 1.5px solid rgba(34, 197, 94, 0.3);
        border-radius: 24px;
        padding: 2rem;
        text-align: center;
        font-family: 'Inter', sans-serif;
        font-size: 1.2rem;
        font-weight: 600;
        color: var(--text-primary);
        margin: 2rem 0;
        box-shadow: 
            var(--shadow-medium),
            0 0 40px rgba(34, 197, 94, 0.1);
        animation: slideInUp 0.8s ease-out;
        position: relative;
    }
    
    .success-glass::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 1px;
        background: linear-gradient(90deg, 
            transparent, 
            rgba(34, 197, 94, 0.8), 
            transparent
        );
        border-radius: 24px 24px 0 0;
    }
    
    /* Enhanced Footer */
    .glass-footer {
        text-align: center;
        margin-top: 4rem;
        padding: 3rem 2rem;
        color: var(--text-secondary);
        font-family: 'Inter', sans-serif;
        background: var(--secondary-glass);
        backdrop-filter: var(--blur-light);
        border-radius: 24px;
        border: 1px solid var(--border-glass);
        box-shadow: var(--shadow-light);
    }
    
    .glass-footer h3 {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.5rem;
        font-weight: 700;
        margin-bottom: 1rem;
        text-shadow: 0 2px 10px rgba(0,0,0,0.1);
        color: var(--text-primary);
    }
    
    .glass-footer p {
        font-size: 1rem;
        opacity: 0.85;
        font-weight: 400;
    }
    
    /* Enhanced Animations */
    @keyframes slideInDown {
        from { 
            transform: translateY(-50px) scale(0.9); 
            opacity: 0; 
        }
        to { 
            transform: translateY(0) scale(1); 
            opacity: 1; 
        }
    }
    
    @keyframes slideInUp {
        from { 
            transform: translateY(50px) scale(0.95); 
            opacity: 0; 
        }
        to { 
            transform: translateY(0) scale(1); 
            opacity: 1; 
        }
    }
    
    @keyframes fadeInUp {
        from { 
            transform: translateY(30px); 
            opacity: 0; 
        }
        to { 
            transform: translateY(0); 
            opacity: 1; 
        }
    }
    
    /* Hide Streamlit elements */
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    header { visibility: hidden; }
    .stDeployButton { visibility: hidden; }
    
    /* Enhanced Responsive Design */
    @media (max-width: 768px) {
        .hero-title { 
            font-size: clamp(2.5rem, 6vw, 4rem);
            letter-spacing: -0.01em;
        }
        
        .hero-subtitle { 
            font-size: clamp(1rem, 2vw, 1.2rem); 
        }
        
        .glass-form { 
            margin: 0 1rem 2rem 1rem; 
            padding: 2rem; 
            border-radius: 24px;
        }
        
        .form-grid { 
            grid-template-columns: 1fr; 
            gap: 1.5rem;
        }
        
        .button-grid { 
            flex-direction: column;
            align-items: center;
            gap: 0.75rem;
        }
        
        .glass-button {
            min-width: 200px;
            padding: 1rem 2rem;
        }
        
        .card-content {
            padding: 2rem;
        }
        
        .main .block-container {
            padding: 1rem 0.5rem;
        }
    }
    
    @media (max-width: 480px) {
        .hero-title { 
            font-size: clamp(2rem, 5vw, 3rem);
        }
        
        .ai-badge {
            padding: 0.8rem 1.5rem;
            font-size: 0.9rem;
        }
        
        .glass-form {
            padding: 1.5rem;
            margin: 0 0.5rem 2rem 0.5rem;
        }
        
        .form-title {
            font-size: clamp(1.5rem, 4vw, 1.8rem);
        }
    }
    
    /* Accessibility improvements */
    @media (prefers-reduced-motion: reduce) {
        .stApp,
        .stApp::before,
        .hero-title,
        .ai-badge,
        .glass-form,
        .glass-card,
        .glass-button,
        .glass-spinner {
            animation: none !important;
        }
        
        * {
            transition: none !important;
        }
    }
    
    /* High contrast mode */
    @media (prefers-contrast: high) {
        :root {
            --primary-glass: rgba(255, 255, 255, 0.3);
            --border-glass: rgba(255, 255, 255, 0.5);
            --text-primary: #ffffff;
            --text-secondary: rgba(255, 255, 255, 0.95);
        }
    }
</style>
""",
    unsafe_allow_html=True,
)

# Hero Section
st.markdown(
    """
<div class="hero-container">
    <div class="ai-badge">
        <span>🤖</span>
        <span>AI-Powered</span>
    </div>
    <h1 class="hero-title">Wonderplanner</h1>
    <p class="hero-subtitle">AI-Powered Trip Planning with Personalized Itineraries & Deals</p>
</div>
""",
    unsafe_allow_html=True,
)

# Form Section with Enhanced Container

st.markdown('<h2 class="form-title">✈️ Plan Your Journey</h2>', unsafe_allow_html=True)

# Create form grid
st.markdown('<div class="form-grid">', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="input-group">', unsafe_allow_html=True)
    st.markdown(
        '<label class="input-label">🛫 Departure City</label>', unsafe_allow_html=True
    )
    origin = st.text_input(
        "",
        placeholder="e.g., New York, London, Tokyo",
        help="Enter your departure city",
        key="origin",
    )
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="input-group">', unsafe_allow_html=True)
    st.markdown(
        '<label class="input-label">🏖️ Destination</label>', unsafe_allow_html=True
    )
    destination = st.text_input(
        "",
        placeholder="e.g., Paris, Bali, Tokyo",
        help="Where would you like to go?",
        key="destination",
    )
    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.markdown('<div class="input-group">', unsafe_allow_html=True)
    st.markdown(
        '<label class="input-label">📅 Departure Date</label>', unsafe_allow_html=True
    )
    start_date = st.date_input("", help="When do you want to leave?", key="start_date")
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="input-group">', unsafe_allow_html=True)
    st.markdown(
        '<label class="input-label">📅 Return Date</label>', unsafe_allow_html=True
    )
    end_date = st.date_input("", help="When do you want to return?", key="end_date")
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

# Budget input
st.markdown('<div class="input-group">', unsafe_allow_html=True)
st.markdown(
    '<label class="input-label">💰 Budget (USD)</label>', unsafe_allow_html=True
)
budget = st.number_input(
    "", min_value=100, step=50, help="Your total travel budget in USD", key="budget"
)
st.markdown("</div>", unsafe_allow_html=True)

# Plan trip button
if st.button("🚀 Generate AI Travel Plan", type="primary"):
    if not all([origin, destination, start_date, end_date, budget]):
        st.error("⚠️ Please fill in all the details to plan your trip!")
    else:
        # Create a placeholder for loading animation
        loading_placeholder = st.empty()

        # Enhanced loading animation
        loading_placeholder.markdown(
            """
        <div class="loading-container">
            <div class="glass-spinner"></div>
            <div class="loading-text">🤖 AI agents are analyzing your preferences...</div>
        </div>
        """,
            unsafe_allow_html=True,
        )

        payload = {
            "origin": origin,
            "destination": destination,
            "start_date": str(start_date),
            "end_date": str(end_date),
            "budget": budget,
        }

        try:
            response = requests.post("http://localhost:8000/run", json=payload)

            if response.ok:
                data = response.json()

                # Store data in session state
                st.session_state.travel_data = {
                    "origin": origin,
                    "destination": destination,
                    "start_date": str(start_date),
                    "end_date": str(end_date),
                    "budget": budget,
                }

                # Clear loading animation
                loading_placeholder.empty()

                # Close the form container
                st.markdown("</div>", unsafe_allow_html=True)

                # Results Container
                st.markdown('<div class="results-container">', unsafe_allow_html=True)

                # Flight Options Section
                st.markdown(
                    """
                <div class="glass-card">
                    <div class="card-content">
                        <h3>✈️ Flight Options</h3>
                        <div class="button-grid">
                """,
                    unsafe_allow_html=True,
                )

                # Flight buttons
                google_flights_url = f"https://www.google.com/travel/flights?q=Flights%20from%20{urllib.parse.quote(origin)}%20to%20{urllib.parse.quote(destination)}%20on%20{start_date}%20through%20{end_date}"
                expedia_url = f"https://www.expedia.com/Flights-Search?flight-type=on&starDate={start_date}&endDate={end_date}&_xpid=11154&cabinClass=economy&mode=search&trip=roundtrip&leg1=from%3A{urllib.parse.quote(origin)}%2Cto%3A{urllib.parse.quote(destination)}%2Cdeparture%3A{start_date}TANYT&leg2=from%3A{urllib.parse.quote(destination)}%2Cto%3A{urllib.parse.quote(origin)}%2Cdeparture%3A{end_date}TANYT&passengers=children%3A0%2Cadults%3A1%2Cseniors%3A0%2Cinfantinlap%3AY"
                kayak_url = f"https://www.kayak.com/flights/{urllib.parse.quote(origin)}-{urllib.parse.quote(destination)}/{start_date}/{end_date}"

                st.markdown(
                    f'<a href="{google_flights_url}" target="_blank" class="glass-button">🔍 Google Flights</a>',
                    unsafe_allow_html=True,
                )
                st.markdown(
                    f'<a href="{expedia_url}" target="_blank" class="glass-button">✈️ Expedia</a>',
                    unsafe_allow_html=True,
                )
                st.markdown(
                    f'<a href="{kayak_url}" target="_blank" class="glass-button">🌐 Kayak</a>',
                    unsafe_allow_html=True,
                )

                st.markdown("</div>", unsafe_allow_html=True)
                if "flights" in data:
                    st.markdown(data["flights"])
                st.markdown("</div></div>", unsafe_allow_html=True)

                # Accommodation Options Section
                st.markdown(
                    """
                <div class="glass-card">
                    <div class="card-content">
                        <h3>🏨 Accommodation Options</h3>
                        <div class="button-grid">
                """,
                    unsafe_allow_html=True,
                )

                # Hotel buttons
                booking_url = f"https://www.booking.com/searchresults.html?ss={urllib.parse.quote(destination)}&checkin={start_date}&checkout={end_date}&group_adults=1&no_rooms=1&group_children=0"
                airbnb_url = f"https://www.airbnb.com/s/{urllib.parse.quote(destination)}/homes?checkin={start_date}&checkout={end_date}&adults=1"
                hotels_url = f"https://www.hotels.com/search.do?destination={urllib.parse.quote(destination)}&q-check-in={start_date}&q-check-out={end_date}&q-rooms=1&q-room-0-adults=1&q-room-0-children=0"

                st.markdown(
                    f'<a href="{booking_url}" target="_blank" class="glass-button">🏨 Booking.com</a>',
                    unsafe_allow_html=True,
                )
                st.markdown(
                    f'<a href="{airbnb_url}" target="_blank" class="glass-button">🏠 Airbnb</a>',
                    unsafe_allow_html=True,
                )
                st.markdown(
                    f'<a href="{hotels_url}" target="_blank" class="glass-button">🏩 Hotels.com</a>',
                    unsafe_allow_html=True,
                )

                st.markdown("</div>", unsafe_allow_html=True)
                if "stay" in data:
                    st.markdown(data["stay"])
                st.markdown("</div></div>", unsafe_allow_html=True)

                # Things to Do Section
                st.markdown(
                    """
                <div class="glass-card">
                    <div class="card-content">
                        <h3>🎯 Things to Do</h3>
                        <div class="button-grid">
                """,
                    unsafe_allow_html=True,
                )

                # Activity buttons
                tripadvisor_url = f"https://www.tripadvisor.com/Search?q={urllib.parse.quote(destination)}&searchSessionId=000&searchNearby=false&sid=&geo=1&ssrc=A"
                viator_url = f"https://www.viator.com/searchResults/all?text={urllib.parse.quote(destination)}"
                getyourguide_url = f"https://www.getyourguide.com/s/?q={urllib.parse.quote(destination)}"

                st.markdown(
                    f'<a href="{tripadvisor_url}" target="_blank" class="glass-button">🎯 TripAdvisor</a>',
                    unsafe_allow_html=True,
                )
                st.markdown(
                    f'<a href="{viator_url}" target="_blank" class="glass-button">🎪 Viator</a>',
                    unsafe_allow_html=True,
                )
                st.markdown(
                    f'<a href="{getyourguide_url}" target="_blank" class="glass-button">📱 GetYourGuide</a>',
                    unsafe_allow_html=True,
                )

                st.markdown("</div>", unsafe_allow_html=True)
                if "activities" in data:
                    st.markdown(data["activities"])
                st.markdown("</div></div>", unsafe_allow_html=True)

                st.markdown("</div>", unsafe_allow_html=True)

                # Success message
                st.markdown(
                    """
                <div class="success-glass">
                    🎉 Your AI-generated travel plan is ready! Click the buttons above to book your trip.
                </div>
                """,
                    unsafe_allow_html=True,
                )

            else:
                # Close form container on error too
                st.markdown("</div>", unsafe_allow_html=True)
                st.error(
                    f"❌ Failed to fetch travel plan. Status code: {response.status_code}"
                )
                if hasattr(response, "text"):
                    st.error(response.text)

        except requests.exceptions.RequestException as e:
            # Close form container on exception
            st.markdown("</div>", unsafe_allow_html=True)
            st.error(f"❌ Failed to connect to the server: {e}")
            st.info("💡 Make sure your backend server is running on localhost:8000")

else:
    # Close form container when button is not pressed
    st.markdown("</div>", unsafe_allow_html=True)

# Footer
st.markdown(
    """
<div class="glass-footer">
    <h3>🌍 Wonderplanner - AI Trip Planner</h3>
    <p>Generate personalized itineraries, accommodation recommendations, and trip deals powered by advanced AI technology</p>
</div>
""",
    unsafe_allow_html=True,
)
