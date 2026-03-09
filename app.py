import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from health_logic import analyze_health

# Must be the first Streamlit command
st.set_page_config(
    page_title="AI Preventive Health Assistant",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Accessibility-focused Premium Custom CSS
custom_css = """
<style>
/* Main Background and Fonts */
.stApp {
    background-color: #0d1117;
    font-family: 'Inter', 'Segoe UI', Arial, sans-serif;
    color: #FFFFFF;
}

/* Base text sizing for larger, readable text (accessible for older folks) */
p, li {
    font-size: 1.25rem !important;
    line-height: 1.6 !important;
}

/* Enlarge input labels */
label {
    font-size: 1.3rem !important;
    font-weight: 600 !important;
    color: #e6edf3 !important;
}

/* Gradient Header */
.gradient-text {
    background: linear-gradient(90deg, #58a6ff 0%, #3fb950 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-size: 3.5rem;
    font-weight: 900;
    margin-bottom: 0.5rem;
    margin-top: -2rem;
    line-height: 1.2;
}

.sub-header {
    color: #8b949e;
    font-size: 1.6rem !important;
    font-weight: 500;
    margin-bottom: 2rem;
}

/* Metric Cards override to make them pop and be highly visible */
[data-testid="stMetricValue"] {
    font-size: 4rem !important;
    font-weight: 900 !important;
    color: #3fb950;
    text-shadow: 1px 1px 2px rgba(0,0,0,0.5);
}

[data-testid="stMetricLabel"] {
    font-size: 1.5rem !important;
    color: #c9d1d9 !important;
}

/* Custom button styling - Massive and obvious */
.stButton>button {
    background: linear-gradient(90deg, #238636 0%, #2ea043 100%);
    color: #ffffff;
    border: 2px solid #3fb950;
    border-radius: 12px;
    padding: 1.2rem 2rem;
    font-size: 1.5rem !important;
    font-weight: 800;
    transition: all 0.3s ease;
    width: 100%;
    margin-top: 1.5rem;
    box-shadow: 0 4px 15px rgba(46, 160, 67, 0.4);
}
.stButton>button:hover {
    transform: translateY(-3px);
    box-shadow: 0 6px 20px rgba(46, 160, 67, 0.6);
    background: linear-gradient(90deg, #2ea043 0%, #3fb950 100%);
}

/* Card layout for results */
.insight-card {
    background-color: #161b22;
    border: 2px solid #30363d;
    border-radius: 16px;
    padding: 2rem;
    margin-bottom: 1.5rem;
    box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
}
.insight-card h4 {
    color: #ffffff;
    font-size: 1.8rem;
    margin-top: 0;
    font-weight: 700;
}
.insight-card p {
    color: #e6edf3;
    font-size: 1.3rem;
    line-height: 1.6;
}

/* Highlight boxes for insights and recommendations */
.highlight-green {
    background-color: rgba(46, 160, 67, 0.15);
    border-left: 6px solid #3fb950;
    padding: 1.5rem;
    border-radius: 8px;
    margin-bottom: 1rem;
    font-size: 1.35rem;
    color: #ffffff;
}
.highlight-yellow {
    background-color: rgba(210, 153, 34, 0.15);
    border-left: 6px solid #e3b341;
    padding: 1.5rem;
    border-radius: 8px;
    margin-bottom: 1rem;
    font-size: 1.35rem;
    color: #ffffff;
}
.highlight-red {
    background-color: rgba(248, 81, 73, 0.15);
    border-left: 6px solid #ff7b72;
    padding: 1.5rem;
    border-radius: 8px;
    margin-bottom: 1rem;
    font-size: 1.35rem;
    color: #ffffff;
}
/* Info highlights */
.highlight-blue {
    background-color: rgba(88, 166, 255, 0.15);
    border-left: 6px solid #58a6ff;
    padding: 1.5rem;
    border-radius: 8px;
    margin-bottom: 1rem;
    font-size: 1.35rem;
    color: #ffffff;
    font-weight: 500;
}
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

# Main Header
st.markdown('<h1 class="gradient-text">My Health Assistant</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">A clear, easy-to-read dashboard for your daily health.</p>', unsafe_allow_html=True)

# Main Form area removed from sidebar
st.markdown("## 📋 Step 1: Tell us about yourself")

col_info1, col_info2, col_info3 = st.columns(3)
with col_info1:
    age = st.number_input("How old are you? (Age)", min_value=18, max_value=120, value=65, step=1)
with col_info2:
    weight = st.number_input("Weight (kg)", min_value=30.0, max_value=250.0, value=70.0, step=0.5)
with col_info3:
    height = st.number_input("Height (cm)", min_value=100.0, max_value=250.0, value=170.0, step=0.5)

st.markdown("---")
st.markdown("## 🚶‍♂️ Step 2: Your Daily Habits")

col_hab1, col_hab2 = st.columns(2)
with col_hab1:
    sleep_hours = st.slider("Usually, how many hours do you sleep at night?", min_value=0.0, max_value=16.0, value=7.0, step=0.5)
with col_hab2:
    exercise_days = st.slider("How many days a week do you do light exercise? (e.g. walking)", min_value=0, max_value=7, value=3, step=1)

diet_qualities = [
    "Poor (Fast food, high sugar)",
    "Average (Some veggies, occasional sweets)",
    "Good (Balanced diet)",
    "Excellent (Healthy home-cooked meals)"
]
diet = st.selectbox("How would you describe your overall diet?", options=diet_qualities, index=2)

st.markdown("---")
analyze_btn = st.button("🌟 Show My Health Results ➔")

# Dashboard Display Logic
if analyze_btn:
    st.markdown("---")
    st.markdown("## 📊 Your Personalized Results")
    
    with st.spinner("Analyzing your health information... please wait a moment."):
        # Run Expert Logic
        results = analyze_health(
            age=age,
            weight_kg=weight,
            height_cm=height,
            sleep_hours=sleep_hours,
            exercise_days_per_week=exercise_days,
            diet_quality=diet
        )
        
        score = results["score"]
        
        # Color scale for score
        if score >= 80:
            score_color = "#3fb950" # Green
            health_status = "Excellent 😄"
        elif score >= 60:
            score_color = "#e3b341" # Yellow
            health_status = "Fair 😐"
        else:
            score_color = "#ff7b72" # Red
            health_status = "Needs Care 😟"

        # Top Row Metrics
        st.markdown("### 🏆 Your Health Score")
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Overall Score", f"{score} / 100")
        m2.metric("Your BMI", f"{results['bmi']}")
        m3.metric("BMI Category", results['bmi_category'])
        m4.metric("Status", health_status)
        
        st.markdown("---")
        
        # Visualizations & Insights Row
        st.markdown("### 🧠 What Our System Says")
        
        if len(results["insights"]) == 0:
            st.markdown(f'<div class="highlight-green">🌟 Everything looks wonderful! Your current habits are perfectly optimal.</div>', unsafe_allow_html=True)
        else:
            for insight in results["insights"]:
                # If the insight contains words like "underweight", "overweight", "obese", "deprived", "Poor", use red/yellow
                if any(w in insight.lower() for w in ["severe", "poor", "obese", "deprived", "sedentary"]):
                    style_class = "highlight-red"
                elif any(w in insight.lower() for w in ["underweight", "overweight", "below", "average", "low"]):
                    style_class = "highlight-yellow"
                elif any(w in insight.lower() for w in ["healthy", "optimal", "excellent", "good"]):
                    style_class = "highlight-green"
                else:
                    style_class = "highlight-yellow"
                    
                st.markdown(f'<div class="{style_class}">ℹ️ {insight}</div>', unsafe_allow_html=True)
            
        st.markdown("---")
        
        # Actionable Recommendations
        st.markdown("### 🎯 What You Can Do Next")
        if len(results["recommendations"]) == 0:
            st.markdown(f'<div class="highlight-green">✅ Keep up the great work! You are maintaining excellent health habits.</div>', unsafe_allow_html=True)
        else:
            for i, rec in enumerate(results["recommendations"]):
                st.markdown(f'<div class="highlight-blue"><strong>Step {i+1}:</strong> {rec}</div>', unsafe_allow_html=True)

else:
    # Empty state UI
    st.markdown('<br>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('''
        <div class="insight-card" style="text-align: center;">
            <h3 style="font-size: 4rem; margin: 0;">🩺</h3>
            <h4 style="font-size: 2rem;">Easy to read</h4>
            <p style="font-size: 1.4rem;">Everything is designed to be clear and readable, with large text and bright buttons.</p>
        </div>
        ''', unsafe_allow_html=True)
    with col2:
        st.markdown('''
        <div class="insight-card" style="text-align: center;">
            <h3 style="font-size: 4rem; margin: 0;">💡</h3>
            <h4 style="font-size: 2rem;">Simple Advice</h4>
            <p style="font-size: 1.4rem;">Get straightforward, practical steps you can take today to feel better.</p>
        </div>
        ''', unsafe_allow_html=True)
