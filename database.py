import sqlite3
import os
from datetime import datetime

# Create database file
db_path = os.path.join(os.path.dirname(__file__), 'student_data.db')

def init_database():
    """Initialize the SQLite database with student records"""
    
    # Connect to database (creates it if doesn't exist)
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Drop existing tables if they exist (for fresh start)
    cursor.execute('DROP TABLE IF EXISTS student_records')
    cursor.execute('DROP TABLE IF EXISTS attendance')
    cursor.execute('DROP TABLE IF EXISTS performance_metrics')
    
    # Create Students table
    cursor.execute('''
    CREATE TABLE student_records (
        student_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        enrollment_date TEXT,
        cgpa REAL,
        total_credits INTEGER,
        semester INTEGER
    )
    ''')
    
    # Create Attendance table
    cursor.execute('''
    CREATE TABLE attendance (
        attendance_id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER NOT NULL,
        classes_attended INTEGER,
        total_classes INTEGER,
        attendance_percentage REAL,
        FOREIGN KEY (student_id) REFERENCES student_records(student_id)
    )
    ''')
    
    # Create Performance Metrics table
    cursor.execute('''
    CREATE TABLE performance_metrics (
        metric_id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER NOT NULL,
        assignment_score REAL,
        mid_term_score REAL,
        final_exam_score REAL,
        project_score REAL,
        participation_score REAL,
        predicted_gpa REAL,
        prediction_date TEXT,
        FOREIGN KEY (student_id) REFERENCES student_records(student_id)
    )
    ''')
    
    # Insert sample student data
    sample_students = [
        ('Raj Kumar', 'raj.kumar@school.com', '2023-01-15', 3.5, 60, 3),
        ('Priya Sharma', 'priya.sharma@school.com', '2023-01-15', 3.8, 60, 3),
        ('Arjun Singh', 'arjun.singh@school.com', '2023-01-15', 3.2, 60, 3),
        ('Neha Patel', 'neha.patel@school.com', '2023-01-15', 3.9, 60, 3),
        ('Vikram Reddy', 'vikram.reddy@school.com', '2023-01-15', 2.8, 60, 3),
        ('Anjali Gupta', 'anjali.gupta@school.com', '2023-01-15', 3.7, 60, 3),
        ('Rohan Desai', 'rohan.desai@school.com', '2023-01-15', 3.1, 60, 3),
        ('Shruti Nair', 'shruti.nair@school.com', '2023-01-15', 3.6, 60, 3),
    ]
    
    cursor.executemany('''
    INSERT INTO student_records (name, email, enrollment_date, cgpa, total_credits, semester)
    VALUES (?, ?, ?, ?, ?, ?)
    ''', sample_students)
    
    # Insert sample attendance data
    sample_attendance = [
        (1, 45, 50, 90.0),
        (2, 48, 50, 96.0),
        (3, 40, 50, 80.0),
        (4, 49, 50, 98.0),
        (5, 35, 50, 70.0),
        (6, 46, 50, 92.0),
        (7, 42, 50, 84.0),
        (8, 47, 50, 94.0),
    ]
    
    cursor.executemany('''
    INSERT INTO attendance (student_id, classes_attended, total_classes, attendance_percentage)
    VALUES (?, ?, ?, ?)
    ''', sample_attendance)
    
    # Insert sample performance metrics
    sample_metrics = [
        (1, 78, 75, 82, 80, 85, 3.45, datetime.now().strftime('%Y-%m-%d')),
        (2, 92, 88, 95, 93, 90, 3.82, datetime.now().strftime('%Y-%m-%d')),
        (3, 70, 68, 75, 72, 70, 3.15, datetime.now().strftime('%Y-%m-%d')),
        (4, 95, 92, 98, 96, 95, 3.92, datetime.now().strftime('%Y-%m-%d')),
        (5, 65, 60, 68, 62, 60, 2.75, datetime.now().strftime('%Y-%m-%d')),
        (6, 88, 85, 90, 87, 88, 3.72, datetime.now().strftime('%Y-%m-%d')),
        (7, 72, 70, 78, 75, 72, 3.12, datetime.now().strftime('%Y-%m-%d')),
        (8, 85, 82, 88, 86, 87, 3.62, datetime.now().strftime('%Y-%m-%d')),
    ]
    
    cursor.executemany('''
    INSERT INTO performance_metrics (student_id, assignment_score, mid_term_score, final_exam_score, project_score, participation_score, predicted_gpa, prediction_date)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', sample_metrics)
    
    # Commit changes
    conn.commit()
    conn.close()
    
    print(f"✓ Database initialized successfully at: {db_path}")
    print("✓ Sample data loaded")
    return db_path

if __name__ == '__main__':
    init_database()
