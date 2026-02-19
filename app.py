"""
ArogyaMitra AI: Rural Healthcare + Traditional Wellness
A Streamlit application for comprehensive health management combining modern medicine and AYUSH.
"""

import streamlit as st
import pandas as pd
from datetime import datetime, date
import re
import logic
import database
import translations

# Indian States and Cities Data
INDIA_STATES_CITIES = {
    "Andaman and Nicobar": ["Port Blair", "Diglipur", "Mayabunder"],
    "Andhra Pradesh": ["Visakhapatnam", "Vijayawada", "Guntur", "Tirupati", "Nellore"],
    "Arunachal Pradesh": ["Itanagar", "Naharlagun", "Pasighat"],
    "Assam": ["Guwahati", "Silchar", "Dibrugarh", "Nagaon"],
    "Bihar": ["Patna", "Gaya", "Bhagalpur", "Muzaffarpur", "Darbhanga"],
    "Chhattisgarh": ["Raipur", "Bhilai", "Durg", "Rajnandgaon"],
    "Dadra and Nagar Haveli": ["Silvassa"],
    "Daman and Diu": ["Daman", "Diu"],
    "Delhi": ["New Delhi", "East Delhi", "North Delhi", "West Delhi"],
    "Goa": ["Panaji", "Margao", "Vasco da Gama"],
    "Gujarat": ["Ahmedabad", "Surat", "Vadodara", "Rajkot", "Gandhinagar"],
    "Haryana": ["Chandigarh", "Faridabad", "Gurgaon", "Hisar"],
    "Himachal Pradesh": ["Shimla", "Solan", "Mandi", "Kangra"],
    "Jharkhand": ["Ranchi", "Jamshedpur", "Dhanbad", "Giridih"],
    "Karnataka": ["Bangalore", "Mysore", "Belgaum", "Mangalore", "Hubli"],
    "Kerala": ["Kochi", "Thiruvananthapuram", "Kozhikode", "Thrissur"],
    "Madhya Pradesh": ["Bhopal", "Indore", "Jabalpur", "Gwalior"],
    "Maharashtra": ["Mumbai", "Pune", "Nagpur", "Aurangabad", "Nashik"],
    "Manipur": ["Imphal", "Ukhrul"],
    "Meghalaya": ["Shillong", "Tura", "Mawkyrwat"],
    "Mizoram": ["Aizawl", "Lunglei"],
    "Nagaland": ["Kohima", "Dimapur"],
    "Odisha": ["Bhubaneswar", "Cuttack", "Rourkela", "Berhampur"],
    "Punjab": ["Chandigarh", "Ludhiana", "Amritsar", "Jalandhar"],
    "Rajasthan": ["Jaipur", "Jodhpur", "Udaipur", "Bikaner", "Ajmer"],
    "Sikkim": ["Gangtok", "Pelling"],
    "Tamil Nadu": ["Chennai", "Coimbatore", "Madurai", "Salem", "Tiruppur"],
    "Telangana": ["Hyderabad", "Warangal", "Nizamabad"],
    "Tripura": ["Agartala", "Udaipur"],
    "Uttar Pradesh": ["Lucknow", "Kanpur", "Varanasi", "Agra", "Meerut"],
    "Uttarakhand": ["Dehradun", "Nainital", "Ghaziabad"],
    "West Bengal": ["Kolkata", "Darjeeling", "Asansol", "Siliguri"],
}

# Page configuration
st.set_page_config(
    page_title="ArogyaMitra AI - Rural Health",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
custom_css = """
<style>
    /* Rural Wellness Theme - Greens and Earth Tones */
    :root {
        --primary-green: #2d6a4f;
        --light-green: #40916c;
        --sage: #95b8a1;
        --earth-brown: #8b7355;
        --cream: #f5f3f0;
    }
    
    /* Main background */
    .stApp {
        background: linear-gradient(135deg, #f5f3f0 0%, #e8dcc8 100%);
    }
    
    /* Custom buttons with rounded style */
    .stButton > button {
        border-radius: 12px;
        padding: 10px 24px;
        font-size: 16px;
        font-weight: 500;
        border: none;
        transition: all 0.3s ease;
        background: linear-gradient(135deg, #2d6a4f 0%, #40916c 100%);
        color: white;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(45, 106, 79, 0.3);
    }
    
    /* Alert button styling */
    .alert-btn > button {
        background: linear-gradient(135deg, #d62828 0%, #f77f00 100%);
    }
    
    /* Header styling */
    h1, h2, h3 {
        color: #2d6a4f;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    /* Cards and containers */
    .stContainer {
        background: white;
        border-radius: 15px;
        padding: 20px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.08);
        border-left: 4px solid #40916c;
    }
    
    /* Input fields */
    .stTextInput > div > div > input,
    .stNumberInput > div > div > input,
    .stSelectbox > div > div > select {
        border-radius: 10px;
        border: 2px solid #95b8a1;
    }
    
    /* Metric cards */
    .metric-card {
        background: linear-gradient(135deg, #e8f5e9 0%, #f1f8e9 100%);
        border-radius: 12px;
        padding: 15px;
        margin: 10px 0;
        border-left: 4px solid #40916c;
    }
    
    /* Progress bar customization */
    .stProgress > div > div {
        background: linear-gradient(90deg, #40916c 0%, #52b788 100%);
    }
    
    /* Table styling */
    .stDataFrame {
        font-size: 14px;
    }
    
    /* Accessible font */
    body {
        font-family: 'Segoe UI', 'Trebuchet MS', sans-serif;
        font-size: 16px;
        line-height: 1.6;
    }
    
    /* Risk score color coding */
    .risk-low { color: #2d6a4f; font-weight: bold; }
    .risk-mild { color: #f77f00; font-weight: bold; }
    .risk-high { color: #d62828; font-weight: bold; }
    
    /* Sidebar styling */
    .sidebar .sidebar-content {
        background: #f5f3f0;
    }
    
    /* ========== NAVBAR STYLING ========== */
    .navbar {
        position: sticky;
        top: 0;
        background: linear-gradient(135deg, #2d6a4f 0%, #40916c 100%);
        padding: 0.75rem 1.5rem;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
        z-index: 999;
        width: 100%;
    }
    
    .navbar-container {
        display: flex;
        justify-content: space-between;
        align-items: center;
        max-width: 100%;
        margin: 0 auto;
    }
    
    .navbar-logo {
        font-size: 24px;
        font-weight: bold;
        color: white;
        text-decoration: none;
        display: flex;
        align-items: center;
        gap: 10px;
    }
    
    .navbar-logo:hover {
        color: #e8f5e9;
    }
    
    .navbar-menu {
        display: flex;
        gap: 2rem;
        align-items: center;
        list-style: none;
        margin: 0;
        padding: 0;
    }
    
    .navbar-menu a, .navbar-menu button {
        color: white;
        text-decoration: none;
        font-weight: 500;
        padding: 0.5rem 1rem;
        border-radius: 6px;
        transition: all 0.3s ease;
        border: none;
        background: transparent;
        cursor: pointer;
        font-size: 14px;
    }
    
    .navbar-menu a:hover, .navbar-menu button:hover {
        background: rgba(255, 255, 255, 0.2);
        color: #e8f5e9;
    }
    
    .navbar-menu a.active {
        background: rgba(255, 255, 255, 0.3);
        border-bottom: 3px solid #e8f5e9;
    }
    
    .language-selector {
        background: rgba(255, 255, 255, 0.2);
        color: white;
        border: 1px solid rgba(255, 255, 255, 0.3);
        padding: 0.5rem 0.75rem;
        border-radius: 6px;
        font-size: 14px;
        cursor: pointer;
        min-width: 130px;
    }
    
    .language-selector:hover {
        background: rgba(255, 255, 255, 0.3);
    }
    
    .language-selector option {
        background: #2d6a4f;
        color: white;
    }
    
    /* Mobile responsiveness */
    @media (max-width: 768px) {
        .navbar-container {
            flex-wrap: wrap;
        }
        
        .navbar-menu {
            gap: 1rem;
            width: 100%;
            margin-top: 0.75rem;
            order: 3;
            flex-basis: 100%;
        }
        
        .navbar-menu a, .navbar-menu button {
            padding: 0.4rem 0.8rem;
            font-size: 13px;
        }
        
        .language-selector {
            min-width: 100px;
            font-size: 13px;
        }
        
        .navbar-logo {
            font-size: 20px;
        }
    }
</style>
"""

st.markdown(custom_css, unsafe_allow_html=True)

# Page constants (fixed, never translated)
PAGE_HOME = "home"
PAGE_SYMPTOM = "symptom_checker"
PAGE_MATERNAL = "maternal_health"
PAGE_AYUSH = "ayush_remedies"
PAGE_EMERGENCY = "phc_emergency"

# Initialize session state
if "user_id" not in st.session_state:
    st.session_state.user_id = f"user_{datetime.now().strftime('%Y%m%d%H%M%S')}"

if "current_page" not in st.session_state:
    st.session_state.current_page = PAGE_HOME

if "language" not in st.session_state:
    st.session_state.language = "en"

if "user_registered" not in st.session_state:
    # Check if user profile exists in database
    st.session_state.user_registered = database.user_profile_exists(st.session_state.user_id)


def _(key: str) -> str:
    """Shorthand function to get translated text."""
    return translations.get_text(key, st.session_state.language)


def get_risk_color(risk_score: float) -> str:
    """Return color based on risk score."""
    if risk_score <= 2:
        return "🟢"  # Green - Low
    elif risk_score <= 4:
        return "🟡"  # Yellow - Mild
    elif risk_score <= 7:
        return "🟠"  # Orange - Moderate
    else:
        return "🔴"  # Red - High


# ============================================================================
# PAGE: WELCOME / LOGIN / SIGNUP
# ============================================================================

def calculate_age(dob):
    """Calculate age from date of birth."""
    today = date.today()
    age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
    return age


def validate_name(name):
    """Validate that name contains only alphabetic characters and spaces."""
    if not name:
        return False, "Name cannot be empty"
    if not re.match(r"^[a-zA-Z\s]+$", name):
        return False, "Name can only contain letters and spaces"
    if len(name) < 2:
        return False, "Name must be at least 2 characters long"
    return True, "Valid"


def page_welcome():
    """Welcome page with user registration/login."""
    st.markdown(
        f"""
        <div style='text-align: center; padding: 50px; background: linear-gradient(135deg, #e8f5e9 0%, #f1f8e9 100%); border-radius: 15px;'>
            <h1 style='color: #2d6a4f; font-size: 56px;'>🌿 {_("app_title")}</h1>
            <h2 style='color: #40916c; font-size: 28px;'>{_("app_subtitle")}</h2>
            <p style='font-size: 18px; color: #666; margin-top: 20px;'>
                {_("app_description")}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    st.divider()
    
    # Welcome message
    st.markdown(
        """
        <div style='text-align: center; padding: 30px;'>
            <h2 style='color: #2d6a4f;'>Welcome to ArogyaMitra AI ✨</h2>
            <p style='font-size: 16px; color: #666;'>
                Please enter your details to continue to your personal health dashboard
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # User registration form
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📝 Your Details")
        
        # Name input
        name = st.text_input(
            "Full Name",
            placeholder="Enter your full name",
            key="welcome_name"
        )
        
        # Validate name
        if name:
            is_valid, message = validate_name(name)
            if not is_valid:
                st.error(message)
        
        # DOB input
        dob = st.date_input(
            "Date of Birth",
            value=date(2000, 1, 1),
            min_value=date(1940, 1, 1),
            max_value=date.today(),
            key="welcome_dob"
        )
        
        # State selection
        state = st.selectbox(
            "Select State/Territory",
            [""] + sorted(list(INDIA_STATES_CITIES.keys())),
            key="welcome_state"
        )
        
        # City selection (depends on state)
        if state:
            cities = INDIA_STATES_CITIES.get(state, [])
            city = st.selectbox(
                "Select City",
                cities,
                key="welcome_city"
            )
        else:
            city = None
            st.info("Please select a state first")
    
    with col2:
        st.subheader("ℹ️ Information")
        
        # Display calculated age
        if name and dob:
            age = calculate_age(dob)
            st.metric("Your Age", f"{age} years", delta=None)
        
        # Display selected info
        if name:
            st.info(f"**Name:** {name}")
        
        if dob:
            st.info(f"**DOB:** {dob.strftime('%B %d, %Y')}")
        
        if state:
            st.info(f"**State:** {state}")
        
        if city:
            st.info(f"**City:** {city}")
    
    st.divider()
    
    # Sign Up / Login Button
    if st.button("✅ Login / Sign Up", use_container_width=True, key="welcome_signup"):
        # Validate all fields
        is_valid, name_msg = validate_name(name)
        
        if not is_valid:
            st.error(f"❌ {name_msg}")
        elif not dob:
            st.error("❌ Please select your date of birth")
        elif not state:
            st.error("❌ Please select a state")
        elif not city:
            st.error("❌ Please select a city")
        else:
            # Calculate age
            age = calculate_age(dob)
            
            # Save user profile to database
            database.save_user_profile(
                st.session_state.user_id,
                name,
                dob.isoformat(),
                state,
                city
            )
            
            # Mark user as registered
            st.session_state.user_registered = True
            
            # Show success message
            st.success(f"✅ Welcome {name}! You are {age} years old.")
            st.info(f"📍 Location: {city}, {state}")
            
            # Navigate to home page
            st.session_state.current_page = PAGE_HOME
            st.balloons()
            
            # Rerun to show home page
            import time
            time.sleep(1)
            st.rerun()


def back_button():
    """Add a back to home button at the top of the page."""
    col1, col2, col3 = st.columns([8, 1, 1])
    with col3:
        if st.button(_("back_home"), use_container_width=True):
            st.session_state.current_page = PAGE_HOME
            st.rerun()


# ============================================================================
# PAGE: HOME / DASHBOARD
# ============================================================================

def page_home():
    """Home page with welcoming dashboard."""
    st.markdown(
        f"""
        <div style='text-align: center; padding: 30px;'>
            <h1 style='color: #2d6a4f; font-size: 48px;'>🌿 {_('app_title')}</h1>
            <h2 style='color: #40916c; font-size: 24px;'>{_('app_subtitle')}</h2>
            <p style='font-size: 18px; color: #666; margin-top: 20px;'>
                {_('app_description')}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    st.divider()
    
    # Welcome message with icons - Clickable cards
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button(_("symptom_checker"), use_container_width=True, key="home_symptom"):
            st.session_state.current_page = PAGE_SYMPTOM
            st.rerun()
        st.markdown(
            f"""
            <div style='text-align: center; padding: 20px; background: #e8f5e9; border-radius: 12px;'>
                <div style='font-size: 40px;'>🩺</div>
                <h3 style='color: #2d6a4f;'>Symptom Checker</h3>
                <p>{_("symptom_card_desc")}</p>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    with col2:
        if st.button(_("maternal_health"), use_container_width=True, key="home_maternal"):
            st.session_state.current_page = PAGE_MATERNAL
            st.rerun()
        st.markdown(
            f"""
            <div style='text-align: center; padding: 20px; background: #f1f8e9; border-radius: 12px;'>
                <div style='font-size: 40px;'>🤰</div>
                <h3 style='color: #2d6a4f;'>Maternal Health</h3>
                <p>{_("maternal_card_desc")}</p>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    with col3:
        if st.button(_("ayush_remedies"), use_container_width=True, key="home_ayush"):
            st.session_state.current_page = PAGE_AYUSH
            st.rerun()
        st.markdown(
            f"""
            <div style='text-align: center; padding: 20px; background: #e8f5e9; border-radius: 12px;'>
                <div style='font-size: 40px;'>🌿</div>
                <h3 style='color: #2d6a4f;'>AYUSH Remedies</h3>
                <p>{_("ayush_card_desc")}</p>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    with col4:
        if st.button(_("phc_emergency"), use_container_width=True, key="home_emergency"):
            st.session_state.current_page = PAGE_EMERGENCY
            st.rerun()
        st.markdown(
            f"""
            <div style='text-align: center; padding: 20px; background: #ffebee; border-radius: 12px;'>
                <div style='font-size: 40px;'>🚨</div>
                <h3 style='color: #d62828;'>PHC Emergency</h3>
                <p>{_("emergency_card_desc")}</p>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    st.divider()
    
    # Key features
    st.subheader(_("key_features"))
    
    feature_col1, feature_col2 = st.columns(2)
    
    with feature_col1:
        st.markdown(f"""
        ### {_("ai_powered_health")}
        - {_("input_symptoms")}
        - {_("get_risk_score")}
        - {_("dual_advice")}
        - {_("track_history")}
        
        ### {_("expert_ayush")}
        - {_("traditional_remedies")}
        - {_("preparation_methods")}
        - {_("benefits_precautions")}
        - {_("evidence_based")}
        """)
    
    with feature_col2:
        st.markdown(f"""
        ### {_("maternal_tracker")}
        - {_("week_by_week")}
        - {_("nutritional_guidelines")}
        - {_("health_reminders")}
        - {_("trimester_tips")}
        
        ### {_("emergency_response")}
        - {_("one_click_alert")}
        - {_("emergency_logging")}
        - {_("location_sharing")}
        - {_("rural_interface")}
        """)
    
    st.divider()
    
    # Quick stats
    st.subheader(_("quick_stats"))
    
    stats_col1, stats_col2, stats_col3, stats_col4 = st.columns(4)
    
    with stats_col1:
        st.metric("📚 " + _("ayush_remedies"), _("ayush_remedies"), _("ayush_remedies_subtitle"))
    
    with stats_col2:
        st.metric("🏥 PHC", _("phc_network"), _("phc_network"))
    
    with stats_col3:
        st.metric("📱 " + _("user_friendly"), _("user_friendly"), _("user_friendly_subtitle"))
    
    with stats_col4:
        st.metric("⚡ " + _("response_time"), _("response_time"), _("response_time_subtitle"))
    
    st.divider()
    
    # Call to action
    st.info(_("get_started"))


# ============================================================================
# PAGE: SYMPTOM CHECKER
# ============================================================================

def page_symptom_checker():
    """AI Symptom Checker page."""
    back_button()
    st.title(_("symptom_checker"))
    st.markdown(_("enter_symptoms"))
    
    st.divider()
    
    # Two column layout
    input_col, result_col = st.columns([1, 1])
    
    with input_col:
        st.subheader(_("enter_symptoms"))
        
        st.write(_("select_symptoms"))
        
        # Common symptoms checkboxes
        symptoms_list = [
            "Fever", "Cough", "Cold", "Headache", "Body Ache",
            "Fatigue", "Diarrhea", "Vomiting", "Chest Pain",
            "Shortness of Breath", "Abdominal Pain", "Nausea",
            "Dizziness", "Rash", "High Blood Pressure", "Low Blood Pressure"
        ]
        
        selected_symptoms = []
        
        # Create 2x8 grid for symptoms
        symptom_cols = st.columns(2)
        col_idx = 0
        
        for symptom in symptoms_list:
            with symptom_cols[col_idx % 2]:
                if st.checkbox(symptom, key=f"symptom_{symptom}"):
                    selected_symptoms.append(symptom)
            col_idx += 1
        
        # Custom symptoms input
        custom_input = st.text_input(
            _("add_other_symptoms"),
            placeholder="e.g., joint pain, sore throat"
        )
        
        if custom_input:
            custom_symptoms = [s.strip() for s in custom_input.split(",")]
            selected_symptoms.extend(custom_symptoms)
        
        st.divider()
        
        # Check button
        if st.button(_("check_button"), key="check_btn"):
            if selected_symptoms:
                # Perform symptom check
                result = logic.perform_symptom_check(selected_symptoms)
                
                # Store in session state
                st.session_state.last_check = result
                st.session_state.last_symptoms = selected_symptoms
                
                # Log to database
                database.log_health_check(
                    st.session_state.user_id,
                    ", ".join(selected_symptoms),
                    result["risk_score"],
                    result["modern_advice"],
                    result["ayush_advice"]
                )
                
                st.success(_("health_check_success"))
            else:
                st.warning(_("select_symptom_warning"))
    
    with result_col:
        st.subheader(_("assessment_results"))
        
        # Display last check if available
        if "last_check" in st.session_state:
            result = st.session_state.last_check
            
            # Risk Score Card
            risk_color = get_risk_color(result["risk_score"])
            
            st.markdown(
                f"""
                <div style='background: linear-gradient(135deg, #e8f5e9 0%, #f1f8e9 100%); 
                            border-radius: 12px; padding: 20px; text-align: center;'>
                    <h3 style='color: #2d6a4f;'>{_("risk_assessment")}</h3>
                    <div style='font-size: 48px; margin: 10px 0;'>{risk_color}</div>
                    <div style='font-size: 36px; font-weight: bold; color: #2d6a4f;'>
                        {result['risk_score']}/10
                    </div>
                    <div style='font-size: 18px; color: #666; text-transform: uppercase;'>
                        {result['severity']} {_("risk_label")}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )
            
            st.divider()
            
            # Modern Preventive Advice
            st.markdown(f"### {_('modern_medicine')}")
            st.info(result["modern_advice"])
            
            st.divider()
            
            # AYUSH Remedy Advice
            st.markdown(f"### {_('ayush_remedies_label')}")
            st.success(result["ayush_advice"])
            
            st.divider()
            
            # Export option
            if st.button(_("save_report")):
                st.success(_("report_saved"))
        else:
            st.info(_("select_symptoms_prompt"))
    
    st.divider()
    
    # Health History
    st.subheader(_("health_history"))
    
    health_history = database.get_user_health_history(st.session_state.user_id)
    
    if health_history:
        history_data = []
        for timestamp, symptoms, risk_score, advice_modern, advice_ayush in health_history:
            history_data.append({
                _("date"): timestamp[:10] if timestamp else "-",
                _("symptoms"): symptoms[:30] + "..." if len(symptoms) > 30 else symptoms,
                _("risk_score"): f"{risk_score}/10",
                _("risk_level"): {1: "🟢 Low", 2: "🟢 Low", 3: "🟢 Low", 4: "🟡 Mild", 5: "🟠 Moderate", 6: "🟠 Moderate", 7: "🟠 Moderate"}.get(int(risk_score), "🔴 High")
            })
        
        df_history = pd.DataFrame(history_data)
        st.dataframe(df_history, use_container_width=True, hide_index=True)
    else:
        st.info(_("no_history"))


# ============================================================================
# PAGE: MATERNAL HEALTH
# ============================================================================

def page_maternal_health():
    """Maternal Health Tracking page."""
    back_button()
    st.title(_("maternal_health"))
    st.markdown(_("pregnancy_description"))
    
    st.divider()
    
    # Input section
    input_col, display_col = st.columns([1, 1])
    
    with input_col:
        st.subheader(_("enter_pregnancy_details"))
        
        current_week = st.number_input(
            _("pregnancy_week"),
            min_value=1,
            max_value=42,
            value=20,
            step=1,
            help=_("week_help")
        )
        
        col1, col2 = st.columns(2)
        
        with col1:
            weight = st.number_input(
                _("current_weight"),
                min_value=30.0,
                max_value=150.0,
                value=60.0,
                step=0.1
            )
        
        with col2:
            blood_pressure = st.text_input(
                _("blood_pressure"),
                value="120/80",
                help=_("bp_format")
            )
        
        notes = st.text_area(
            _("additional_notes"),
            placeholder=_("notes_placeholder"),
            height=80
        )
        
        if st.button(_("pregnancy_insights"), key="pregnancy_check"):
            # Perform pregnancy check
            pregnancy_data = logic.perform_pregnancy_check(current_week)
            
            # Store in session state
            st.session_state.pregnancy_data = pregnancy_data
            
            # Log to database
            database.log_pregnancy_check(
                st.session_state.user_id,
                current_week,
                weight,
                blood_pressure,
                notes
            )
            
            st.success(_("pregnancy_recorded"))
    
    with display_col:
        st.subheader(_("your_progress"))
        
        if "pregnancy_data" in st.session_state:
            preg_data = st.session_state.pregnancy_data
            
            # Progress bar
            st.markdown(f"### Week {preg_data['week']} - {preg_data['trimester']}")
            progress = preg_data['progress_percentage']
            st.progress(progress / 100)
            st.write(f"**{_('progress_complete').format(progress=progress)}**")
            
            st.divider()
            
            # Key metrics
            col1, col2, col3 = st.columns(3)
            
            with col1:
                weeks_left = max(0, 40 - preg_data['week'])
                st.metric(_("weeks_remaining"), f"{weeks_left} weeks")
            
            with col2:
                st.metric(_("pregnancy_tracker").split()[1], preg_data['trimester'][-1])
            
            with col3:
                st.metric(_("status"), _("on_track"))
        else:
            st.info(_("enter_week_prompt"))
    
    st.divider()
    
    # Detailed tips based on pregnancy data
    if "pregnancy_data" in st.session_state:
        preg_data = st.session_state.pregnancy_data
        
        # Create tabs for different tip categories
        tab1, tab2, tab3 = st.tabs([_("nutrition"), _("health"), _("wellness")])
        
        with tab1:
            st.markdown(f"### {_('nutrition_diet_tips')}")
            st.info(preg_data['nutrition_tip'])
            
            st.markdown(f"#### {_('nutritional_needs')}")
            nutrition_table = pd.DataFrame({
                _("nutrient"): ["Iron", "Calcium", "Protein", "Folic Acid", "Vitamin D"],
                _("daily_need"): ["27 mg", "1000 mg", "70g", "400-800 mcg", "600 IU"],
                _("sources"): ["Spinach, Meat, Beans", "Dairy, Greens", "Eggs, Fish, Legumes", "Leafy Greens", "Sunlight, Eggs"]
            })
            st.table(nutrition_table)
        
        with tab2:
            st.markdown(f"### {_('health_medical_tips')}")
            st.info(preg_data['health_tip'])
            
            st.markdown(f"#### {_('recommended_checkups')}")
            health_table = pd.DataFrame({
                _("week_range"): ["8-12 weeks", "16-20 weeks", "24 weeks", "28-32 weeks", "36-40 weeks"],
                _("check_type"): ["First Trimester Screening", "Quad Screening", "Glucose Test", "Anemia Check", "Final Ultrasound"],
                _("priority"): ["High", "Medium", "High", "High", "High"]
            })
            st.table(health_table)
        
        with tab3:
            st.markdown(f"### {_('wellness_lifestyle')}")
            st.info(preg_data['wellness_tip'])
            
            st.markdown(f"#### {_('safe_exercises')}")
            st.write(f"""
            - **{_('walking')}**
            - **{_('swimming')}**
            - **{_('yoga')}**
            - **{_('kegels')}**
            - **{_('stretching')}**
            
            {_('avoid_exercises')}
            """)
    
    st.divider()
    
    # Warning signs section
    st.subheader(_("warning_signs"))
    
    warning_col1, warning_col2 = st.columns(2)
    
    with warning_col1:
        st.markdown(f"""
        ### {_("maternal_emergencies")}
        - {_("severe_bleeding")}
        - {_("severe_abdominal")}
        - {_("loss_consciousness")}
        - {_("severe_headache")}
        """)
    
    with warning_col2:
        st.markdown(f"""
        - {_("sudden_swelling")}
        - {_("difficulty_breathing")}
        - {_("water_leaking")}
        - {_("labor_contractions")}
        """)


# ============================================================================
# PAGE: AYUSH REMEDIES LIBRARY
# ============================================================================

def page_ayush_remedies():
    """AYUSH Remedies Library page."""
    back_button()
    st.title(_("ayush_remedies"))
    st.markdown(_("remedies_description"))
    
    st.divider()
    
    # Get remedies from database
    remedies = database.get_ayush_remedies()
    
    if remedies:
        # Display remedies in cards
        for remedy in remedies:
            remedy_name, condition, preparation, benefits, precautions = remedy
            
            with st.expander(f"🌿 {remedy_name}", expanded=False):
                col1, col2 = st.columns([1, 1])
                
                with col1:
                    st.markdown(f"**{_('for_condition')}** {condition}")
                    st.markdown(f"**{_('how_to_use')}**\n{preparation}")
                
                with col2:
                    st.markdown(f"**{_('benefits')}**\n{benefits}")
                    st.warning(f"**{_('precautions')}:** {precautions}")
        
        st.divider()
        
        # Summary statistics
        st.subheader(_("remedies_summary"))
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric(_("total_remedies"), len(remedies), _("in_library"))
        
        with col2:
            conditions = set(r[1] for r in remedies)
            st.metric(_("conditions_covered"), len(conditions), _("different_issues"))
        
        with col3:
            st.metric(_("tradition"), _("ancient_wisdom"))
    else:
        st.info(_("no_remedies"))


# ============================================================================
# PAGE: PHC SOS / EMERGENCY
# ============================================================================

def page_phc_emergency():
    """PHC SOS - Emergency Alert page."""
    back_button()
    st.title(_("phc_emergency"))
    st.markdown(_("emergency_description"))
    
    st.divider()
    
    # Large alert section
    alert_col, info_col = st.columns([2, 1])
    
    with alert_col:
        st.subheader(_("emergency_details"))
        
        col1, col2 = st.columns(2)
        
        with col1:
            alert_type = st.selectbox(
                _("alert_type"),
                [
                    _("maternal_emergency"),
                    _("medical_emergency"),
                    _("injury_accident"),
                    _("mental_health_crisis"),
                    _("other")
                ]
            )
        
        with col2:
            severity = st.selectbox(
                _("severity_level"),
                [_("critical"), _("high"), _("moderate")]
            )
        
        location = st.text_input(
            _("location"),
            placeholder="",
            help=_("location_help")
        )
        
        description = st.text_area(
            _("description_emergency"),
            placeholder=_("description_placeholder"),
            height=100
        )
        
        st.divider()
        
        # Large alert button
        col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
        
        with col_btn2:
            if st.button(
                _("alert_button"),
                use_container_width=True,
                key="alert_phc_btn"
            ):
                # Log emergency alert
                database.log_emergency_alert(
                    st.session_state.user_id,
                    alert_type,
                    location,
                    severity
                )
                
                # Show success messages
                st.success(_("alert_sent"))
                st.balloons()
                
                st.markdown(f"""
                ### {_("alert_summary")}
                - **{_("alert_type_label")}** {alert_type}
                - **{_("alert_severity")}** {severity}
                - **{_("alert_location")}** {location if location else _("not_specified")}
                - **{_("alert_time")}** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
                
                {_("phc_contact_soon")}
                """)
                
                st.warning(f"""
                **{_("keep_phone_accessible")}**
                - {_("phc_response_time")}
                - {_("call_emergency")}
                """)
    
    with info_col:
        st.subheader(_("quick_info"))
        
        st.markdown(f"""
        ### {_("emergency_response_header")}
        {_("instant_notification")}  
        {_("location_tracking")}  
        {_("priority_dispatch")}  
        {_("availability")}  
        
        ### {_("what_phc_will_do")}
        - {_("send_ambulance")}
        - {_("prepare_team")}
        - {_("arrange_transport")}
        """)
    
    st.divider()
    
    # Emergency history
    st.subheader(_("emergency_history"))
    
    emergency_history = database.get_emergency_history(st.session_state.user_id)
    
    if emergency_history:
        history_data = []
        for timestamp, alert_type, location, severity in emergency_history:
            history_data.append({
                _("time"): timestamp[:19] if timestamp else "-",
                _("alert_type"): alert_type,
                _("location"): location if location else _("not_specified"),
                _("severity_level"): severity
            })
        
        df_alerts = pd.DataFrame(history_data)
        st.dataframe(df_alerts, use_container_width=True, hide_index=True)
    else:
        st.info(_("no_alerts"))
    
    st.divider()
    
    # Safety information
    st.subheader(_("important_safety"))
    
    safety_col1, safety_col2 = st.columns(2)
    
    with safety_col1:
        st.markdown(f"""
        ### {_("maternal_emergencies")}
        {_("severe_bleeding")}  
        {_("loss_consciousness")}  
        {_("severe_abdominal")}  
        {_("difficulty_breathing")}  
        {_("water_leaking")}  
        """)
    
    with safety_col2:
        st.markdown(f"""
        ### {_("other_emergencies")}
        {_("chest_pain")}  
        {_("severe_injuries")}  
        {_("poisoning")}  
        {_("unconsciousness")}  
        {_("allergic_reactions")}  
        """)





# ============================================================================
# MAIN APP LAYOUT
# ============================================================================

def main():
    """Main application layout with navigation."""
    
    # Check if user is registered
    if not st.session_state.user_registered:
        page_welcome()
        return
    
    # Sidebar navigation
    st.sidebar.title("🏥 " + _("app_title"))
    st.sidebar.markdown("---")
    
    # Language selector
    st.sidebar.markdown("### " + _("language"))
    language_options = {"English": "en", "हिंदी (Hindi)": "hi", "भोजपुरी (Bhojpuri)": "bho"}
    selected_lang_index = 0
    if st.session_state.language == "hi":
        selected_lang_index = 1
    elif st.session_state.language == "bho":
        selected_lang_index = 2
    
    selected_lang = st.sidebar.radio(
        "Select Language",
        list(language_options.keys()),
        index=selected_lang_index,
        label_visibility="collapsed"
    )
    new_language = language_options[selected_lang]
    if new_language != st.session_state.language:
        st.session_state.language = new_language
    
    st.sidebar.markdown("---")
    
    # Page mapping with constants as keys
    pages = {
        PAGE_HOME: page_home,
        PAGE_SYMPTOM: page_symptom_checker,
        PAGE_MATERNAL: page_maternal_health,
        PAGE_AYUSH: page_ayush_remedies,
        PAGE_EMERGENCY: page_phc_emergency,
    }
    
    # Page display names (translated based on language)
    page_display_names = {
        PAGE_HOME: _("home"),
        PAGE_SYMPTOM: _("symptom_checker"),
        PAGE_MATERNAL: _("maternal_health"),
        PAGE_AYUSH: _("ayush_remedies"),
        PAGE_EMERGENCY: _("phc_emergency"),
    }
    
    # Get current page from session state
    if st.session_state.current_page not in pages:
        st.session_state.current_page = PAGE_HOME
    
    # Find the index of current page
    page_list = list(pages.keys())
    current_index = page_list.index(st.session_state.current_page)
    
    # Get display names for radio button
    display_names = [page_display_names[page_key] for page_key in page_list]
    
    selected_display_name = st.sidebar.radio(
        "Navigation",
        display_names,
        index=current_index
    )
    
    # Convert display name back to page constant
    for page_key, display_name in page_display_names.items():
        if display_name == selected_display_name:
            st.session_state.current_page = page_key
            break
    
    # User info in sidebar
    st.sidebar.markdown("---")
    st.sidebar.markdown("### " + _("user_info"))
    
    # Fetch user profile
    user_profile = database.get_user_profile(st.session_state.user_id)
    
    if user_profile:
        user_id, name, dob, state, city = user_profile
        st.sidebar.text(f"👤 **{name}**")
        st.sidebar.text(f"📍 {city}, {state}")
        
        # Calculate age
        dob_date = datetime.fromisoformat(dob).date()
        age = calculate_age(dob_date)
        st.sidebar.text(f"🎂 {age} years old")
    
    st.sidebar.text(f"{_('user_id')} {st.session_state.user_id[:12]}...")
    st.sidebar.text(f"{_('date_label')} {datetime.now().strftime('%Y-%m-%d')}")
    
    # Logout button
    if st.sidebar.button("🚪 Logout", use_container_width=True, key="logout_btn"):
        st.session_state.user_registered = False
        st.session_state.user_id = f"user_{datetime.now().strftime('%Y%m%d%H%M%S')}"
        st.rerun()
    
    # About section
    st.sidebar.markdown("---")
    st.sidebar.markdown("### " + _("about"))
    st.sidebar.info(_("about_text"))
    
    # Execute selected page
    pages[st.session_state.current_page]()


# Run the app
if __name__ == "__main__":
    main()
