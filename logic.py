"""
Backend logic for ArogyaMitra AI: Health risk scoring and pregnancy tracking.
"""

# Symptom to risk score mapping
SYMPTOM_RISK_MAP = {
    "fever": 4,
    "cough": 3,
    "cold": 2,
    "headache": 3,
    "body_ache": 3,
    "fatigue": 2,
    "diarrhea": 4,
    "vomiting": 5,
    "chest_pain": 8,
    "shortness_of_breath": 7,
    "abdominal_pain": 5,
    "nausea": 3,
    "dizziness": 4,
    "rash": 4,
    "high_blood_pressure": 6,
    "low_blood_pressure": 5,
    "diabetes": 6,
    "asthma": 5,
}

# Modern preventive advice
MODERN_PREVENTIVE_ADVICE = {
    "low": "Maintain regular exercise, balanced diet, and adequate sleep. Hydrate well and practice good hygiene.",
    "mild": "Monitor symptoms closely. If symptoms persist beyond 3 days, consult a healthcare professional.",
    "moderate": "Consider visiting a Primary Health Centre (PHC) for proper diagnosis. Avoid self-medication.",
    "high": "URGENT: Please visit your nearest PHC or hospital immediately. Do not delay.",
}

# AYUSH remedy suggestions by symptom
AYUSH_REMEDIES_BY_SYMPTOM = {
    "fever": "Tulsi (Holy Basil) boiled with water helps reduce fever. Drink warm twice daily.",
    "cough": "Tulsi leaves boiled in water or honey ginger mixture can ease cough.",
    "cold": "Ginger-turmeric tea boosts immunity. Add honey for additional benefits.",
    "headache": "Brahmi tea can help with tension headaches. Peppermint oil on temples also helps.",
    "body_ache": "Ginger bath soaks or warm oil massage with sesame oil provides relief.",
    "fatigue": "Ashwagandha with warm milk enhances energy. Take daily for 2-3 weeks.",
    "diarrhea": "Triphala at night helps with digestion. Also consume buttermilk with carom seeds.",
    "vomiting": "Ginger juice with honey is effective. Fresh mint leaves in water also helps.",
    "nausea": "Ginger water or fennel tea provides relief from nausea.",
    "abdominal_pain": "Ginger tea and light diet for 1-2 days. Turmeric milk with honey helps.",
    "dizziness": "Brahmi oil massage on head. Vitamin-rich diet with proper nutrition.",
    "rash": "Neem paste applied locally. Neem water bath for overall relief.",
    "general": "Ashwagandha for overall immunity. Regular Tulsi water helps prevent infections.",
}

# Pregnancy tracking data: week-wise tips
PREGNANCY_TIPS = {
    1: {
        "nutrition": "Start folic acid supplements (400 mcg daily). Include iron-rich foods.",
        "health": "Book your first antenatal appointment at PHC.",
        "tips": "Avoid smoking and alcohol. Get adequate rest.",
    },
    12: {
        "nutrition": "Increase protein intake. Include dairy, nuts, and legumes.",
        "health": "Get first trimester screening done (12 weeks scan).",
        "tips": "Morning sickness common. Eat small, frequent meals.",
    },
    20: {
        "nutrition": "Ensure adequate calcium (1000 mg daily) for bone development.",
        "health": "Get mid-trimester scan (20 weeks) for fetal development check.",
        "tips": "Moderate exercise like walking keeps you healthy.",
    },
    28: {
        "nutrition": "Iron-fortified foods to prevent anemia. Include jaggery, spinach.",
        "health": "Get glucose screening test done.",
        "tips": "Monitor blood pressure regularly. Rest with legs elevated.",
    },
    36: {
        "nutrition": "High protein diet. Include ghee and dry fruits for energy.",
        "health": "Prepare for labor. Get final ultrasound. Check fetal position.",
        "tips": "Pelvic floor exercises (Kegel exercises) strengthen muscles for labor.",
    },
    40: {
        "nutrition": "Light, easy-to-digest meals. Include black cumin and sesame seeds.",
        "health": "Delivery can happen anytime. Stay close to healthcare facility.",
        "tips": "Stay calm and positive. Practice breathing exercises. Go to hospital if water breaks.",
    },
}

# Default pregnancy tips for weeks not listed
DEFAULT_PREGNANCY_TIP = {
    "nutrition": "Ensure balanced diet with fruits, vegetables, whole grains, and protein.",
    "health": "Regular antenatal checkups every 4 weeks (monthly). Monitor weight and blood pressure.",
    "tips": "Stay active with light exercise. Get 7-8 hours sleep. Manage stress through yoga.",
}


def calculate_risk_score(symptoms: list) -> tuple[float, str]:
    """
    Calculate health risk score based on symptoms.
    Returns: (risk_score: 1-10, severity_level: str)
    """
    if not symptoms:
        return 1.0, "low"
    
    # Calculate base score from symptoms
    total_score = 0
    matched_symptoms = 0
    
    for symptom in symptoms:
        symptom_lower = symptom.lower().replace(" ", "_")
        if symptom_lower in SYMPTOM_RISK_MAP:
            total_score += SYMPTOM_RISK_MAP[symptom_lower]
            matched_symptoms += 1
    
    # If no symptoms matched, default low risk
    if matched_symptoms == 0:
        return 1.0, "low"
    
    # Average the risk score
    avg_score = total_score / matched_symptoms
    
    # Normalize to 1-10 scale
    risk_score = min(10, max(1, avg_score))
    
    # Determine severity level
    if risk_score <= 2:
        severity = "low"
    elif risk_score <= 4:
        severity = "mild" 
    elif risk_score <= 7:
        severity = "moderate"
    else:
        severity = "high"
    
    return round(risk_score, 1), severity


def get_modern_preventive_advice(risk_score: float, severity: str) -> str:
    """Get modern medical preventive advice based on risk level."""
    return MODERN_PREVENTIVE_ADVICE.get(severity, MODERN_PREVENTIVE_ADVICE["low"])


def get_ayush_remedy_advice(symptoms: list) -> str:
    """Get AYUSH/Traditional remedy suggestions based on symptoms."""
    if not symptoms:
        return AYUSH_REMEDIES_BY_SYMPTOM.get("general", "Consult an Ayurvedic practitioner.")
    
    advice_list = []
    for symptom in symptoms:
        symptom_lower = symptom.lower().replace(" ", "_")
        if symptom_lower in AYUSH_REMEDIES_BY_SYMPTOM:
            advice_list.append(AYUSH_REMEDIES_BY_SYMPTOM[symptom_lower])
    
    if not advice_list:
        return AYUSH_REMEDIES_BY_SYMPTOM.get("general", "Consult an Ayurvedic practitioner.")
    
    return " | ".join(advice_list)


def get_pregnancy_tips(week: int) -> dict:
    """Get pregnancy tips for the given week."""
    # Find the closest week with predefined tips
    available_weeks = sorted(PREGNANCY_TIPS.keys())
    
    # If exact week exists, return it
    if week in PREGNANCY_TIPS:
        return PREGNANCY_TIPS[week]
    
    # Find the closest lower week
    closest_week = None
    for w in available_weeks:
        if w <= week:
            closest_week = w
    
    # Return tips for closest week or default
    if closest_week:
        return PREGNANCY_TIPS[closest_week]
    else:
        return DEFAULT_PREGNANCY_TIP


def calculate_pregnancy_progress(current_week: int) -> float:
    """Calculate pregnancy progress percentage."""
    # Standard pregnancy is ~40 weeks
    max_week = 40
    progress = min(100, (current_week / max_week) * 100)
    return round(progress, 1)


def get_trimester(week: int) -> str:
    """Determine trimester based on pregnancy week."""
    if week <= 13:
        return "First Trimester"
    elif week <= 26:
        return "Second Trimester"
    else:
        return "Third Trimester"


def perform_symptom_check(symptoms_list: list) -> dict:
    """
    Complete symptom check: calculate risk, get advice.
    Returns: dict with risk_score, severity, modern_advice, ayush_advice
    """
    risk_score, severity = calculate_risk_score(symptoms_list)
    modern_advice = get_modern_preventive_advice(risk_score, severity)
    ayush_advice = get_ayush_remedy_advice(symptoms_list)
    
    return {
        "risk_score": risk_score,
        "severity": severity,
        "modern_advice": modern_advice,
        "ayush_advice": ayush_advice,
    }


def perform_pregnancy_check(week: int) -> dict:
    """
    Complete pregnancy tracking: get tips and progress.
    Returns: dict with tips, progress, trimester, etc.
    """
    tips = get_pregnancy_tips(week)
    progress = calculate_pregnancy_progress(week)
    trimester = get_trimester(week)
    
    return {
        "week": week,
        "trimester": trimester,
        "progress_percentage": progress,
        "nutrition_tip": tips["nutrition"],
        "health_tip": tips["health"],
        "wellness_tip": tips["tips"],
    }
