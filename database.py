import sqlite3

# Connect to database
connection = sqlite3.connect("patients.db")

cursor = connection.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS patients (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    patient_name TEXT,

    gender TEXT,

    pregnancies INTEGER,

    glucose REAL,

    blood_pressure REAL,

    skin_thickness REAL,

    insulin REAL,

    bmi REAL,

    diabetes_pedigree REAL,

    age INTEGER,

    prediction TEXT,

    confidence REAL,

    prediction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP

)
""")

connection.commit()
connection.close()

print("Database created successfully!")