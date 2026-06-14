import streamlit as st
import sqlite3
import pandas as pd
import json
from datetime import datetime
from model import StudentPerformanceModel

# Page configuration
st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .metric-box {
        background-color: #f0f4ff;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
    }
    </style>
    """, unsafe_allow_html=True)

# Header
st.title("🎓 Student Performance Prediction System")
st.write("### ML Project | Python, SQL, Scikit-learn, Pandas")

# Initialize model
try:
    model = StudentPerformanceModel()
    model.load_model()
except:
    st.error("Model not loaded. Run model.py first!")

# Get database connection
def get_db_connection():
    conn = sqlite3.connect('student_data.db')
    conn.row_factory = sqlite3.Row
    return conn

# Main app
tab1, tab2, tab3 = st.tabs(["📊 Make Prediction", "👥 Students Database", "📈 Analytics"])

# TAB 1: PREDICTION
with tab1:
    st.header("Make a Prediction")
    
    col1, col2 = st.columns(2)
    
    with col1:
        attendance = st.slider("Attendance %", 0, 100, 85)
        assignment = st.slider("Assignment Score (0-100)", 0, 100, 80)
        midterm = st.slider("Mid-term Score (0-100)", 0, 100, 78)
        final = st.slider("Final Exam Score (0-100)", 0, 100, 82)
    
    with col2:
        project = st.slider("Project Score (0-100)", 0, 100, 85)
        participation = st.slider("Participation Score (0-100)", 0, 100, 80)
        semester = st.selectbox("Semester", [1, 2, 3, 4, 5, 6], index=2)
        credits = st.slider("Total Credits", 0, 120, 60)
    
    # Prediction button
    if st.button("🔮 Predict GPA", use_container_width=True, type="primary"):
        student_data = {
            'attendance_percentage': attendance,
            'assignment_score': assignment,
            'mid_term_score': midterm,
            'final_exam_score': final,
            'project_score': project,
            'participation_score': participation,
            'semester': semester,
            'total_credits': credits
        }
        
        try:
            prediction = model.predict_performance(student_data)
            
            # Display result
            col1, col2 = st.columns(2)
            
            with col1:
                st.metric("Predicted GPA", f"{prediction:.2f}", delta=None)
            
            with col2:
                # Determine status and risk
                if prediction >= 3.7:
                    status = "🟢 Excellent"
                    risk = "🟢 Very Low"
                elif prediction >= 3.3:
                    status = "🟢 Good"
                    risk = "🟡 Low"
                elif prediction >= 2.7:
                    status = "🟡 Average"
                    risk = "🟠 Medium"
                elif prediction >= 2.0:
                    status = "🔴 Below Average"
                    risk = "🔴 High"
                else:
                    status = "🔴 Critical"
                    risk = "🔴 Very High"
                
                st.write(f"**Status:** {status}")
                st.write(f"**Risk Level:** {risk}")
            
            # Save to database
            try:
                conn = get_db_connection()
                cursor = conn.cursor()
                cursor.execute('''
                    INSERT INTO performance_metrics (
                        student_id, assignment_score, mid_term_score, 
                        final_exam_score, project_score, participation_score,
                        predicted_gpa, prediction_date
                    ) VALUES (1, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    assignment, midterm, final, project, participation,
                    prediction, datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                ))
                conn.commit()
                conn.close()
            except:
                pass
                
        except Exception as e:
            st.error(f"Error making prediction: {str(e)}")

# TAB 2: STUDENTS DATABASE
with tab2:
    st.header("Students Database")
    
    try:
        conn = get_db_connection()
        students = conn.execute('SELECT * FROM student_records').fetchall()
        conn.close()
        
        if students:
            # Display students
            for student in students:
                col1, col2, col3 = st.columns([2, 2, 1])
                with col1:
                    st.write(f"**{student['name']}**")
                with col2:
                    st.write(f"📧 {student['email']}")
                with col3:
                    st.metric("GPA", f"{student['cgpa']:.2f}")
                st.divider()
        else:
            st.info("No students found in database")
            
    except Exception as e:
        st.error(f"Error loading students: {str(e)}")

# TAB 3: ANALYTICS
with tab3:
    st.header("Analytics & Insights")
    
    col1, col2 = st.columns(2)
    
    # Feature Importance
    with col1:
        st.subheader("Feature Importance")
        try:
            importance = model.get_feature_importance()
            importance_df = pd.DataFrame([
                {"Feature": k, "Importance": v} 
                for k, v in sorted(importance.items(), key=lambda x: x[1], reverse=True)
            ])
            st.bar_chart(importance_df.set_index("Feature"))
        except:
            st.info("Feature importance not available")
    
    # Database Statistics
    with col2:
        st.subheader("Database Statistics")
        try:
            conn = get_db_connection()
            stats = conn.execute('''
                SELECT 
                    COUNT(*) as total_students,
                    ROUND(AVG(cgpa), 2) as avg_gpa,
                    ROUND(MAX(cgpa), 2) as max_gpa,
                    ROUND(MIN(cgpa), 2) as min_gpa
                FROM student_records
            ''').fetchone()
            conn.close()
            
            col1_stat, col2_stat = st.columns(2)
            with col1_stat:
                st.metric("Total Students", stats['total_students'])
                st.metric("Average GPA", f"{stats['avg_gpa']:.2f}")
            with col2_stat:
                st.metric("Highest GPA", f"{stats['max_gpa']:.2f}")
                st.metric("Lowest GPA", f"{stats['min_gpa']:.2f}")
                
        except Exception as e:
            st.error(f"Error loading analytics: {str(e)}")

# Footer
st.divider()
st.markdown("""
    <div style='text-align: center; color: gray; font-size: 0.9em;'>
    Student Performance Prediction System | ML Project 2026
    </div>
    """, unsafe_allow_html=True)