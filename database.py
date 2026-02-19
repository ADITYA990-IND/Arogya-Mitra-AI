import sqlite3
from datetime import datetime
from pathlib import Path

# Database file path
DB_PATH = Path(__file__).parent / "arogya_mitra.db"

def init_database():
    """Initialize SQLite database with tables."""
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()
    
    # User profiles table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_profiles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT UNIQUE,
            name TEXT,
            dob TEXT,
            state TEXT,
            city TEXT,
            created_at TEXT,
            updated_at TEXT
        )
    """)
    
    # Health logs table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS health_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT,
            timestamp TEXT,
            symptoms TEXT,
            risk_score REAL,
            advice_modern TEXT,
            advice_ayush TEXT,
            created_at TEXT
        )
    """)
    
    # Pregnancy tracking table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pregnancy_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT,
            week INTEGER,
            timestamp TEXT,
            weight REAL,
            blood_pressure TEXT,
            notes TEXT,
            created_at TEXT
        )
    """)
    
    # Emergency alerts table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS emergency_alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT,
            alert_type TEXT,
            location TEXT,
            severity TEXT,
            timestamp TEXT,
            created_at TEXT
        )
    """)
    
    # AYUSH remedies library
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ayush_remedies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            remedy_name TEXT,
            condition TEXT,
            preparation TEXT,
            benefits TEXT,
            precautions TEXT
        )
    """)
    
    conn.commit()
    
    # Seed AYUSH remedies if not already present
    cursor.execute("SELECT COUNT(*) FROM ayush_remedies")
    if cursor.fetchone()[0] == 0:
        seed_ayush_remedies(cursor, conn)
    
    conn.close()

def seed_ayush_remedies(cursor, conn):
    """Seed the database with traditional AYUSH remedies."""
    remedies = [
        (
            "Tulsi (Holy Basil)",
            "Cough, Cold, Fever",
            "Boil fresh tulsi leaves in water for 5 minutes. Drink warm.",
            "Boosts immunity, reduces fever, clears respiratory passages",
            "Not recommended for pregnant women without consultation"
        ),
        (
            "Ashwagandha",
            "Stress, Immunity, General Wellness",
            "Mix 1 teaspoon Ashwagandha powder with warm milk daily.",
            "Reduces stress, improves immunity, enhances energy levels",
            "Consult doctor if diabetic or pregnant"
        ),
        (
            "Neem",
            "Skin Issues, Infection Prevention",
            "Boil neem leaves and apply the water to affected areas.",
            "Natural antibacterial properties, purifies blood, treats infections",
            "Avoid during pregnancy and breastfeeding"
        ),
        (
            "Ginger (Adrak)",
            "Digestion, Nausea, Joint Pain",
            "Boil fresh ginger slices in water for 5 minutes.",
            "Aids digestion, reduces nausea, relieves joint pain",
            "Safe for most, but limit during high acid conditions"
        ),
        (
            "Triphala",
            "Digestion, Immune Support",
            "Mix 1 teaspoon Triphala powder in warm water before bed.",
            "Gentle laxative, improves digestion, detoxifies body",
            "Generally safe, start with small amounts"
        ),
        (
            "Brahmi",
            "Memory, Mental Clarity, Stress",
            "Boil dried brahmi leaves and drink as tea or fresh juice.",
            "Enhances cognitive function, reduces anxiety, improves focus",
            "Consult before use if on medications"
        ),
    ]
    
    cursor.executemany("""
        INSERT INTO ayush_remedies (remedy_name, condition, preparation, benefits, precautions)
        VALUES (?, ?, ?, ?, ?)
    """, remedies)
    
    conn.commit()

def log_health_check(user_id, symptoms, risk_score, advice_modern, advice_ayush):
    """Log a health check to the database."""
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()
    
    cursor.execute("""
        INSERT INTO health_logs (user_id, timestamp, symptoms, risk_score, advice_modern, advice_ayush, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (user_id, datetime.now().isoformat(), symptoms, risk_score, advice_modern, advice_ayush, datetime.now().isoformat()))
    
    conn.commit()
    conn.close()

def log_pregnancy_check(user_id, week, weight=None, blood_pressure=None, notes=None):
    """Log pregnancy tracking data."""
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()
    
    cursor.execute("""
        INSERT INTO pregnancy_logs (user_id, week, timestamp, weight, blood_pressure, notes, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (user_id, week, datetime.now().isoformat(), weight, blood_pressure, notes, datetime.now().isoformat()))
    
    conn.commit()
    conn.close()

def log_emergency_alert(user_id, alert_type, location, severity):
    """Log an emergency alert."""
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()
    
    cursor.execute("""
        INSERT INTO emergency_alerts (user_id, alert_type, location, severity, timestamp, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (user_id, alert_type, location, severity, datetime.now().isoformat(), datetime.now().isoformat()))
    
    conn.commit()
    conn.close()

def get_ayush_remedies():
    """Fetch all AYUSH remedies from database."""
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()
    
    cursor.execute("SELECT remedy_name, condition, preparation, benefits, precautions FROM ayush_remedies")
    remedies = cursor.fetchall()
    
    conn.close()
    return remedies

def get_user_health_history(user_id):
    """Fetch health check history for a user."""
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT timestamp, symptoms, risk_score, advice_modern, advice_ayush
        FROM health_logs
        WHERE user_id = ?
        ORDER BY created_at DESC
        LIMIT 10
    """, (user_id,))
    
    history = cursor.fetchall()
    conn.close()
    return history

def get_emergency_history(user_id):
    """Fetch emergency alerts for a user."""
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT timestamp, alert_type, location, severity
        FROM emergency_alerts
        WHERE user_id = ?
        ORDER BY created_at DESC
        LIMIT 5
    """, (user_id,))
    
    alerts = cursor.fetchall()
    conn.close()
    return alerts


def save_user_profile(user_id, name, dob, state, city):
    """Save or update user profile."""
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()
    
    try:
        cursor.execute("""
            INSERT INTO user_profiles (user_id, name, dob, state, city, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (user_id, name, dob, state, city, datetime.now().isoformat(), datetime.now().isoformat()))
    except sqlite3.IntegrityError:
        # User profile already exists, update it
        cursor.execute("""
            UPDATE user_profiles
            SET name = ?, dob = ?, state = ?, city = ?, updated_at = ?
            WHERE user_id = ?
        """, (name, dob, state, city, datetime.now().isoformat(), user_id))
    
    conn.commit()
    conn.close()


def get_user_profile(user_id):
    """Fetch user profile by user_id."""
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT user_id, name, dob, state, city
        FROM user_profiles
        WHERE user_id = ?
    """, (user_id,))
    
    profile = cursor.fetchone()
    conn.close()
    return profile


def user_profile_exists(user_id):
    """Check if user profile exists."""
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()
    
    cursor.execute("SELECT id FROM user_profiles WHERE user_id = ?", (user_id,))
    exists = cursor.fetchone() is not None
    
    conn.close()
    return exists

# Initialize database on import
init_database()
