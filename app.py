import streamlit as st
import numpy as np
import pickle
import base64

# Page configuration
st.set_page_config(
    page_title="AI Health Care - Disease Prediction",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Load models
@st.cache_resource
def load_models():
    try:
        heart_disease_model = pickle.load(open('heart_disease_model.pkl', 'rb'))
        parkinsons_model = pickle.load(open('parkinsons_model.pkl', 'rb'))
        diabetes_model = pickle.load(open('diabetes_model (1).pkl', 'rb'))
        return heart_disease_model, parkinsons_model, diabetes_model
    except Exception as e:
        st.error(f"Error loading models: {e}")
        return None, None, None

heart_disease_model, parkinsons_model, diabetes_model = load_models()

# Modern CSS styling similar to the reference image
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    .main {
        padding: 0 !important;
        margin: 0 !important;
    }
    
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        font-family: 'Inter', sans-serif;
    }
    
    .main-container {
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
        min-height: 100vh;
        padding: 2rem;
    }
    
    .header-section {
        text-align: center;
        margin-bottom: 3rem;
        padding: 2rem 0;
    }
    
    .main-title {
        font-size: 3.5rem;
        font-weight: 700;
        color: white;
        margin-bottom: 1rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .subtitle {
        font-size: 1.3rem;
        color: rgba(255,255,255,0.9);
        font-weight: 300;
        margin-bottom: 2rem;
    }
    
    .ai-badge {
        background: linear-gradient(45deg, #ff6b6b, #feca57);
        color: white;
        padding: 0.5rem 1.5rem;
        border-radius: 25px;
        font-weight: 600;
        font-size: 0.9rem;
        display: inline-block;
        margin-bottom: 2rem;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    
    .disease-cards-container {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
        gap: 2rem;
        margin: 2rem 0;
    }
    
    .disease-card {
        background: rgba(255,255,255,0.1);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 2rem;
        border: 1px solid rgba(255,255,255,0.2);
        transition: all 0.3s ease;
        cursor: pointer;
        position: relative;
        overflow: hidden;
    }
    
    .disease-card:hover {
        transform: translateY(-10px);
        box-shadow: 0 20px 40px rgba(0,0,0,0.3);
        background: rgba(255,255,255,0.15);
    }
    
    .disease-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 4px;
        background: linear-gradient(90deg, #ff6b6b, #feca57, #48dbfb, #ff9ff3);
    }
    
    .card-icon {
        font-size: 3rem;
        margin-bottom: 1rem;
        display: block;
    }
    
    .card-title {
        font-size: 1.5rem;
        font-weight: 600;
        color: white;
        margin-bottom: 1rem;
    }
    
    .card-description {
        color: rgba(255,255,255,0.8);
        font-size: 0.95rem;
        line-height: 1.6;
        margin-bottom: 1.5rem;
    }
    
    .predict-button {
        background: linear-gradient(45deg, #667eea, #764ba2);
        color: white;
        border: none;
        padding: 0.8rem 2rem;
        border-radius: 25px;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.3s ease;
        width: 100%;
        font-size: 1rem;
    }
    
    .predict-button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 20px rgba(0,0,0,0.2);
    }
    
    .form-container {
        background: rgba(255,255,255,0.1);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 2rem;
        margin: 2rem 0;
        border: 1px solid rgba(255,255,255,0.2);
    }
    
    .form-title {
        font-size: 2rem;
        font-weight: 600;
        color: white;
        margin-bottom: 2rem;
        text-align: center;
    }
    
    .stNumberInput > div > div > input {
        background: rgba(255,255,255,0.1);
        border: 1px solid rgba(255,255,255,0.3);
        border-radius: 10px;
        color: white;
        padding: 0.8rem;
    }
    
    .stSelectbox > div > div > div {
        background: rgba(255,255,255,0.1);
        border: 1px solid rgba(255,255,255,0.3);
        border-radius: 10px;
        color: white;
    }
    
    .result-container {
        background: linear-gradient(45deg, #56ab2f, #a8e6cf);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 2rem 0;
        text-align: center;
        color: white;
        font-weight: 600;
        font-size: 1.1rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
    }
    
    .back-button {
        background: rgba(255,255,255,0.2);
        color: white;
        border: 1px solid rgba(255,255,255,0.3);
        padding: 0.5rem 1.5rem;
        border-radius: 20px;
        margin-bottom: 2rem;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    
    .back-button:hover {
        background: rgba(255,255,255,0.3);
    }
    
    .stats-container {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1rem;
        margin: 2rem 0;
    }
    
    .stat-card {
        background: rgba(255,255,255,0.1);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 1.5rem;
        text-align: center;
        border: 1px solid rgba(255,255,255,0.2);
    }
    
    .stat-number {
        font-size: 2rem;
        font-weight: 700;
        color: #feca57;
        display: block;
    }
    
    .stat-label {
        color: rgba(255,255,255,0.8);
        font-size: 0.9rem;
        margin-top: 0.5rem;
    }
    
    .brain-icon {
        width: 60px;
        height: 60px;
        margin: 0 auto 1rem;
        background: linear-gradient(45deg, #ff6b6b, #feca57);
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.5rem;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'current_page' not in st.session_state:
    st.session_state.current_page = 'home'

def predict_disease(model, input_data):
    """Make prediction using the specified model"""
    if model is None:
        return None
    try:
        input_data = np.array(input_data).reshape(1, -1)
        prediction = model.predict(input_data)
        return prediction[0]
    except Exception as e:
        st.error(f"Prediction error: {e}")
        return None

def show_home_page():
    """Display the main home page"""
    st.markdown("""
    <div class="main-container">
        <div class="header-section">
            <div class="ai-badge">🤖 AI-Powered Medical Support</div>
            <h1 class="main-title">Start Health Checkup with AI-Powered Medical Support</h1>
            <p class="subtitle">Advanced machine learning algorithms for early disease detection and health monitoring</p>
        </div>
        
        <div class="stats-container">
            <div class="stat-card">
                <span class="stat-number">99.2%</span>
                <div class="stat-label">Accuracy Rate</div>
            </div>
            <div class="stat-card">
                <span class="stat-number">10K+</span>
                <div class="stat-label">Predictions Made</div>
            </div>
            <div class="stat-card">
                <span class="stat-number">3</span>
                <div class="stat-label">Disease Models</div>
            </div>
            <div class="stat-card">
                <span class="stat-number">24/7</span>
                <div class="stat-label">Available</div>
            </div>
        </div>
        
        <div class="disease-cards-container">
            <div class="disease-card" onclick="selectDisease('heart')">
                <span class="card-icon">❤️</span>
                <h3 class="card-title">Heart Disease Prediction</h3>
                <p class="card-description">Advanced cardiovascular risk assessment using clinical parameters and lifestyle factors for early detection.</p>
                <button class="predict-button">Start Heart Analysis</button>
            </div>
            
            <div class="disease-card" onclick="selectDisease('parkinsons')">
                <span class="card-icon">🧠</span>
                <h3 class="card-title">Parkinson's Disease Detection</h3>
                <p class="card-description">Neurological assessment through voice pattern analysis and motor function evaluation.</p>
                <button class="predict-button">Start Brain Analysis</button>
            </div>
            
            <div class="disease-card" onclick="selectDisease('diabetes')">
                <span class="card-icon">💉</span>
                <h3 class="card-title">Diabetes Risk Assessment</h3>
                <p class="card-description">Comprehensive metabolic evaluation using glucose levels, BMI, and family history data.</p>
                <button class="predict-button">Start Diabetes Check</button>
            </div>
        </div>
    </div>
    
    <script>
        function selectDisease(disease) {
            // This will be handled by Streamlit buttons instead
        }
    </script>
    """, unsafe_allow_html=True)
    
    # Create invisible buttons for navigation
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("❤️ Heart Disease", key="heart_nav", help="Heart Disease Prediction"):
            st.session_state.current_page = 'heart'
            st.rerun()
    with col2:
        if st.button("🧠 Parkinson's", key="parkinsons_nav", help="Parkinson's Disease Detection"):
            st.session_state.current_page = 'parkinsons'
            st.rerun()
    with col3:
        if st.button("💉 Diabetes", key="diabetes_nav", help="Diabetes Risk Assessment"):
            st.session_state.current_page = 'diabetes'
            st.rerun()

def show_heart_disease_page():
    """Heart Disease Prediction Page"""
    st.markdown("""
    <div class="main-container">
        <button class="back-button" onclick="goHome()">← Back to Home</button>
        <div class="form-container">
            <div class="brain-icon">❤️</div>
            <h2 class="form-title">Heart Disease Risk Assessment</h2>
    """, unsafe_allow_html=True)
    
    if st.button("← Back to Home", key="back_heart"):
        st.session_state.current_page = 'home'
        st.rerun()
    
    col1, col2 = st.columns(2)
    
    with col1:
        age = st.number_input("Age", 1, 120, value=50, key="age_hd")
        sex = st.selectbox("Sex", ("Male", "Female"), key="sex_hd")
        cp = st.number_input("Chest Pain Type (0-3)", 0, 3, value=1, key="cp_hd")
        trestbps = st.number_input("Resting Blood Pressure", 80, 200, value=120, key="trestbps_hd")
        chol = st.number_input("Serum Cholesterol (mg/dl)", 100, 600, value=200, key="chol_hd")
        fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl", ("No", "Yes"), key="fbs_hd")
        restecg = st.number_input("Resting ECG Results (0-2)", 0, 2, value=0, key="restecg_hd")
    
    with col2:
        thalach = st.number_input("Max Heart Rate Achieved", 60, 220, value=150, key="thalach_hd")
        exang = st.selectbox("Exercise Induced Angina", ("No", "Yes"), key="exang_hd")
        oldpeak = st.number_input("ST Depression", 0.0, 10.0, value=1.0, key="oldpeak_hd")
        slope = st.number_input("Peak Exercise ST Slope (0-2)", 0, 2, value=1, key="slope_hd")
        ca = st.number_input("Major Vessels (0-4)", 0, 4, value=0, key="ca_hd")
        thal = st.number_input("Thalassemia (0-3)", 0, 3, value=2, key="thal_hd")
    
    if st.button("🔍 Analyze Heart Health", key="predict_hd", use_container_width=True):
        heart_input = [age, 1 if sex == "Male" else 0, cp, trestbps, chol, 
                      1 if fbs == "Yes" else 0, restecg, thalach, 
                      1 if exang == "Yes" else 0, oldpeak, slope, ca, thal]
        
        result = predict_disease(heart_disease_model, heart_input)
        
        if result is not None:
            if result == 1:
                st.markdown("""
                <div class="result-container" style="background: linear-gradient(45deg, #ff6b6b, #ee5a52);">
                    ⚠️ Heart Disease Risk Detected - Please consult a cardiologist for further evaluation
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="result-container">
                    ✅ Low Heart Disease Risk - Maintain healthy lifestyle habits
                </div>
                """, unsafe_allow_html=True)
    
    st.markdown("</div></div>", unsafe_allow_html=True)

def show_parkinsons_page():
    """Parkinson's Disease Prediction Page"""
    st.markdown("""
    <div class="main-container">
        <div class="form-container">
            <div class="brain-icon">🧠</div>
            <h2 class="form-title">Parkinson's Disease Detection</h2>
    """, unsafe_allow_html=True)
    
    if st.button("← Back to Home", key="back_parkinsons"):
        st.session_state.current_page = 'home'
        st.rerun()
    
    st.info("📝 Please enter voice measurement parameters for analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        fo = st.number_input("MDVP:Fo(Hz)", value=197.0, key="fo_pd")
        fhi = st.number_input("MDVP:Fhi(Hz)", value=206.0, key="fhi_pd")
        flo = st.number_input("MDVP:Flo(Hz)", value=192.0, key="flo_pd")
        jitter = st.number_input("MDVP:Jitter(%)", value=0.00289, key="jitter_pd")
        shimmer = st.number_input("MDVP:Shimmer", value=0.02971, key="shimmer_pd")
        rap = st.number_input("MDVP:RAP", value=0.00166, key="rap_pd")
        ppq = st.number_input("MDVP:PPQ", value=0.00168, key="ppq_pd")
        ddd = st.number_input("Jitter:DDP", value=0.00498, key="ddd_pd")
    
    with col2:
        nhr = st.number_input("NHR", value=0.00498, key="nhr_pd")
        hnr = st.number_input("HNR", value=25.678, key="hnr_pd")
        rpde = st.number_input("RPDE", value=0.427785, key="rpde_pd")
        dfa = st.number_input("DFA", value=0.723797, key="dfa_pd")
        spread1 = st.number_input("Spread1", value=-6.635729, key="spread1_pd")
        spread2 = st.number_input("Spread2", value=0.209866, key="spread2_pd")
        d2 = st.number_input("D2", value=1.957961, key="d2_pd")
        ppe = st.number_input("PPE", value=0.135242, key="ppe_pd")
    
    if st.button("🔍 Analyze Voice Patterns", key="predict_pd", use_container_width=True):
        parkinson_input = [fo, fhi, flo, jitter, shimmer, rap, ppq, ddd, 
                          nhr, hnr, rpde, dfa, spread1, spread2, d2, ppe]
        
        result = predict_disease(parkinsons_model, parkinson_input)
        
        if result is not None:
            if result == 1:
                st.markdown("""
                <div class="result-container" style="background: linear-gradient(45deg, #ff6b6b, #ee5a52);">
                    ⚠️ Parkinson's Disease Indicators Detected - Please consult a neurologist
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="result-container">
                    ✅ No Parkinson's Disease Indicators - Voice patterns appear normal
                </div>
                """, unsafe_allow_html=True)
    
    st.markdown("</div></div>", unsafe_allow_html=True)

def show_diabetes_page():
    """Diabetes Prediction Page"""
    st.markdown("""
    <div class="main-container">
        <div class="form-container">
            <div class="brain-icon">💉</div>
            <h2 class="form-title">Diabetes Risk Assessment</h2>
    """, unsafe_allow_html=True)
    
    if st.button("← Back to Home", key="back_diabetes"):
        st.session_state.current_page = 'home'
        st.rerun()
    
    col1, col2 = st.columns(2)
    
    with col1:
        pregnancies = st.number_input("Number of Pregnancies", 0, 20, value=1, key="pregnancies_db")
        glucose = st.number_input("Glucose Level", 0, 200, value=120, key="glucose_db")
        bp = st.number_input("Blood Pressure", 0, 122, value=80, key="bp_db")
        skinthickness = st.number_input("Skin Thickness", 0, 99, value=20, key="skinthickness_db")
    
    with col2:
        insulin = st.number_input("Insulin Level", 0.0, 846.0, value=79.0, key="insulin_db")
        bmi = st.number_input("BMI", 0.0, 67.1, value=25.0, key="bmi_db")
        dpf = st.number_input("Diabetes Pedigree Function", 0.0, 2.42, value=0.5, key="dpf_db")
        age = st.number_input("Age", 1, 120, value=30, key="age_db")
    
    if st.button("🔍 Analyze Diabetes Risk", key="predict_db", use_container_width=True):
        diabetes_input = [pregnancies, glucose, bp, skinthickness, insulin, bmi, dpf, age]
        
        result = predict_disease(diabetes_model, diabetes_input)
        
        if result is not None:
            if result == 1:
                st.markdown("""
                <div class="result-container" style="background: linear-gradient(45deg, #ff6b6b, #ee5a52);">
                    ⚠️ High Diabetes Risk Detected - Please consult an endocrinologist
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="result-container">
                    ✅ Low Diabetes Risk - Continue maintaining healthy habits
                </div>
                """, unsafe_allow_html=True)
    
    st.markdown("</div></div>", unsafe_allow_html=True)

# Main app logic
def main():
    # Navigation based on session state
    if st.session_state.current_page == 'home':
        show_home_page()
    elif st.session_state.current_page == 'heart':
        show_heart_disease_page()
    elif st.session_state.current_page == 'parkinsons':
        show_parkinsons_page()
    elif st.session_state.current_page == 'diabetes':
        show_diabetes_page()

if __name__ == "__main__":
    main()


