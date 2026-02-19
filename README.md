# ArogyaMitra AI - Rural Healthcare + Traditional Wellness

A comprehensive Streamlit application combining Modern Medicine and AYUSH (Ayurveda) for rural healthcare management.

## 🎯 Project Overview

**ArogyaMitra AI** is designed for rural communities to access quality healthcare information combining:
- Modern preventive medical advice
- Traditional AYUSH remedies and wisdom
- Maternal health tracking
- Emergency response coordination with Primary Health Centres (PHC)

## 📁 Project Structure

```
ArogyaMitra AI/
├── app.py                 # Main Streamlit application with UI/UX
├── logic.py              # Backend logic for health scoring and pregnancy tracking
├── database.py           # SQLite database setup and AYUSH remedies library
├── requirements.txt      # Python dependencies
├── arogya_mitra.db       # SQLite database (auto-generated)
└── README.md            # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip package manager 

### Installation

1. Navigate to the project directory:
```bash
cd "ArogyaMitra AI"
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run app.py
```

4. Open in browser:
```
http://localhost:8501
```

## ✨ Features

### 🏠 Home Dashboard
- Welcoming interface with rural wellness theme (greens and earth tones)
- Quick feature overview with icons
- Key statistics and calls-to-action

### 🩺 AI Symptom Checker
- **Input**: Select from 16+ common symptoms or add custom ones
- **Output**: 
  - Health Risk Score (1-10)
  - Severity Level (Low/Mild/Moderate/High)
  - Modern preventive medicine advice
  - AYUSH traditional remedy suggestions
- **Database**: Automatic logging of all health checks
- **History**: View past health assessments

### 🤰 Maternal Health Tracker
- **Week-by-week tracking** (1-42 weeks of pregnancy)
- **Progress visualization** with progress bars
- **Trimester information** and milestone tracking
- **Personalized tips** for:
  - Nutrition & diet
  - Health checkups
  - Wellness & lifestyle
- **Nutritional requirements** table
- **Warning signs** for emergency situations
- **Health history** logging

### 🌿 AYUSH Remedies Library
- **6+ pre-seeded traditional remedies**:
  - Tulsi (Holy Basil) - Cough, Cold, Fever
  - Ashwagandha - Stress, Immunity
  - Neem - Skin Issues, Infections
  - Ginger - Digestion, Joint Pain
  - Triphala - Digestion, Immune Support
  - Brahmi - Memory, Mental Clarity
- **Details for each remedy**:
  - Conditions treated
  - Preparation methods
  - Health benefits
  - Safety precautions

### 🚨 PHC Emergency Alert
- **One-click emergency notification**
- **Alert types**: Maternal emergency, Medical emergency, Injury/Accident, etc.
- **Severity levels**: Critical, High, Moderate
- **Location sharing** for faster PHC response
- **Emergency history** tracking
- **Safety guidelines** for various situations

## 🗄️ Database

### Tables
1. **health_logs** - Stores symptom checks and risk assessments
2. **pregnancy_logs** - Tracks pregnancy progress and health metrics
3. **emergency_alerts** - Records all emergency notifications
4. **ayush_remedies** - Library of traditional remedies

### Pre-seeded Data
- 6 traditional AYUSH remedies with complete information
- Ready-to-use remedy database

## 💾 Backend Logic (`logic.py`)

### Core Functions

#### Health Risk Scoring
- `calculate_risk_score(symptoms)` - Calculates 1-10 risk score
- `get_modern_preventive_advice(risk_score)` - Medical recommendations
- `get_ayush_remedy_advice(symptoms)` - Traditional remedy suggestions
- `perform_symptom_check(symptoms_list)` - Complete health assessment

#### Pregnancy Tracking
- `get_pregnancy_tips(week)` - Trimester-specific information
- `calculate_pregnancy_progress(week)` - Progress percentage
- `get_trimester(week)` - Current trimester
- `perform_pregnancy_check(week)` - Complete pregnancy assessment

## 🎨 UI/UX Design

### Theme
- **Primary Color**: #2d6a4f (Dark Green - Trust & Healthcare)
- **Secondary Color**: #40916c (Light Green - Growth & Wellness)
- **Accent Color**: #8b7355 (Earth Brown - Tradition)
- **Background**: Cream (#f5f3f0) and earth tones

### Accessibility Features
- Large, readable fonts (16px base)
- High contrast color schemes
- Rounded buttons (12px border-radius)
- Clear icons for every feature
- Simple rural-friendly interface
- Multi-language ready

## 📊 Data Flow

```
User Input
    ↓
Streamlit Frontend (app.py)
    ↓
Backend Logic (logic.py)
    ├── Health Risk Calculation
    ├── Pregnancy Tracking
    └── Emergency Response
    ↓
Database (database.py)
    └── SQLite3 (arogya_mitra.db)
    ↓
User Output & History
```

## 🔒 Data Privacy

- All data stored locally in SQLite database
- No cloud synchronization
- No external data transmission
- User control over all health information
- HIPAA-friendly local storage

## ⚠️ Important Notes

1. **This is a prototype** - For production use, integrate with:
   - Official PHC systems
   - Government health networks
   - Telemedicine providers

2. **Emergency Response** - This app supplements, not replaces:
   - Direct PHC contact
   - Emergency hotlines
   - Medical professionals

3. **Medical Advice** - Always consult healthcare professionals for:
   - Serious symptoms
   - Pregnancy complications
   - Medication changes

## 📱 Browser Support

- Chrome/Chromium (Recommended)
- Firefox
- Safari
- Edge
- Mobile browsers (Android/iOS)

## 🛠️ Customization

### Add More Remedies
Edit `database.py` and add to `seed_ayush_remedies()`:
```python
("Remedy Name", "Condition", "Preparation", "Benefits", "Precautions")
```

### Modify Risk Scoring
Edit `SYMPTOM_RISK_MAP` in `logic.py` to adjust risk weights.

### Update Pregnancy Tips
Add/modify entries in `PREGNANCY_TIPS` dictionary in `logic.py`.

## 📦 Dependencies

- **streamlit** - Web app framework
- **pandas** - Data manipulation
- **sqlalchemy** - Database ORM
- **plotly** - Data visualization
- **python-dateutil** - Date handling

## 🐛 Troubleshooting

1. **Streamlit not found**:
   ```bash
   python -m pip install streamlit
   ```

2. **Database errors**:
   - Delete `arogya_mitra.db` to reset
   - App will auto-create on next run

3. **Port already in use**:
   ```bash
   streamlit run app.py --server.port 8502
   ```

## 📞 Support & Feedback

For issues, feature requests, or feedback, please contact the development team.

## 📄 License

This project is designed for rural healthcare. Use and modify as needed.

## 🙏 Acknowledgments

- Built with Streamlit for rapid development
- AYUSH wisdom from traditional Indian medicine
- Dedicated to rural health improvement

---

**Last Updated**: February 2025  
**Version**: 1.0.0 (Prototype)
"# Arogya-Mitra-AI" 
