from flask import Flask, render_template_string, request, jsonify
from flask_cors import CORS
import sqlite3
import json
from datetime import datetime
from model import StudentPerformanceModel
import os

app = Flask(__name__)
CORS(app)

# Initialize model
model = StudentPerformanceModel()
model.load_model()

# HTML Template
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Student Performance Prediction System</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
        }
        
        header {
            text-align: center;
            color: white;
            margin-bottom: 40px;
            padding: 30px 0;
        }
        
        h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        
        .subtitle {
            font-size: 1.1em;
            opacity: 0.9;
        }
        
        .content {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 30px;
            margin-bottom: 30px;
        }
        
        .card {
            background: white;
            border-radius: 10px;
            padding: 30px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }
        
        .card h2 {
            color: #667eea;
            margin-bottom: 20px;
            font-size: 1.5em;
        }
        
        .form-group {
            margin-bottom: 15px;
        }
        
        label {
            display: block;
            margin-bottom: 5px;
            color: #333;
            font-weight: 500;
        }
        
        input, select {
            width: 100%;
            padding: 10px;
            border: 2px solid #e0e0e0;
            border-radius: 5px;
            font-size: 1em;
            transition: border-color 0.3s;
        }
        
        input:focus, select:focus {
            outline: none;
            border-color: #667eea;
        }
        
        button {
            width: 100%;
            padding: 12px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 5px;
            font-size: 1em;
            font-weight: 600;
            cursor: pointer;
            transition: transform 0.2s;
        }
        
        button:hover {
            transform: translateY(-2px);
        }
        
        .result {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 5px;
            margin-top: 20px;
            display: none;
        }
        
        .result.show {
            display: block;
        }
        
        .gpa-box {
            text-align: center;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-radius: 5px;
            margin: 15px 0;
        }
        
        .gpa-value {
            font-size: 2.5em;
            font-weight: bold;
        }
        
        .gpa-label {
            font-size: 0.9em;
            opacity: 0.9;
        }
        
        .stats-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 15px;
            margin-top: 20px;
        }
        
        .stat-item {
            background: #f0f4ff;
            padding: 15px;
            border-radius: 5px;
            border-left: 4px solid #667eea;
        }
        
        .stat-label {
            color: #666;
            font-size: 0.9em;
        }
        
        .stat-value {
            color: #333;
            font-size: 1.3em;
            font-weight: bold;
        }
        
        .students-list {
            max-height: 400px;
            overflow-y: auto;
        }
        
        .student-item {
            padding: 15px;
            border-bottom: 1px solid #eee;
            cursor: pointer;
            transition: background 0.2s;
        }
        
        .student-item:hover {
            background: #f5f5f5;
        }
        
        .student-name {
            font-weight: 600;
            color: #333;
        }
        
        .student-email {
            font-size: 0.9em;
            color: #666;
        }
        
        .student-gpa {
            display: inline-block;
            background: #667eea;
            color: white;
            padding: 2px 8px;
            border-radius: 3px;
            font-size: 0.85em;
            margin-top: 5px;
        }
        
        .dashboard {
            grid-column: 1 / -1;
        }
        
        .chart-container {
            margin-bottom: 20px;
        }
        
        .loading {
            display: none;
            text-align: center;
            color: #667eea;
        }
        
        .loading.show {
            display: block;
        }
        
        @media (max-width: 768px) {
            .content {
                grid-template-columns: 1fr;
            }
            
            h1 {
                font-size: 1.8em;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🎓 Student Performance Prediction System</h1>
            <p class="subtitle">ML Project | Python, SQL, Scikit-learn, Pandas</p>
        </header>
        
        <div class="content">
            <!-- Prediction Card -->
            <div class="card">
                <h2>📊 Make Prediction</h2>
                <form id="predictionForm">
                    <div class="form-group">
                        <label for="attendance">Attendance %</label>
                        <input type="number" id="attendance" min="0" max="100" value="85" required>
                    </div>
                    
                    <div class="form-group">
                        <label for="assignment">Assignment Score (0-100)</label>
                        <input type="number" id="assignment" min="0" max="100" value="80" required>
                    </div>
                    
                    <div class="form-group">
                        <label for="midterm">Mid-term Score (0-100)</label>
                        <input type="number" id="midterm" min="0" max="100" value="78" required>
                    </div>
                    
                    <div class="form-group">
                        <label for="final">Final Exam Score (0-100)</label>
                        <input type="number" id="final" min="0" max="100" value="82" required>
                    </div>
                    
                    <div class="form-group">
                        <label for="project">Project Score (0-100)</label>
                        <input type="number" id="project" min="0" max="100" value="85" required>
                    </div>
                    
                    <div class="form-group">
                        <label for="participation">Participation Score (0-100)</label>
                        <input type="number" id="participation" min="0" max="100" value="80" required>
                    </div>
                    
                    <div class="form-group">
                        <label for="semester">Semester</label>
                        <select id="semester" required>
                            <option value="1">1</option>
                            <option value="2">2</option>
                            <option value="3" selected>3</option>
                            <option value="4">4</option>
                            <option value="5">5</option>
                            <option value="6">6</option>
                        </select>
                    </div>
                    
                    <div class="form-group">
                        <label for="credits">Total Credits</label>
                        <input type="number" id="credits" min="0" value="60" required>
                    </div>
                    
                    <button type="submit">🔮 Predict GPA</button>
                </form>
                
                <div class="loading" id="loading">
                    <p>Predicting...</p>
                </div>
                
                <div class="result" id="result">
                    <div class="gpa-box">
                        <div class="gpa-label">Predicted GPA</div>
                        <div class="gpa-value" id="predictedGPA">3.85</div>
                    </div>
                    <div class="stats-grid">
                        <div class="stat-item">
                            <div class="stat-label">Status</div>
                            <div class="stat-value" id="status">Excellent</div>
                        </div>
                        <div class="stat-item">
                            <div class="stat-label">Risk Level</div>
                            <div class="stat-value" id="risk">Low</div>
                        </div>
                    </div>
                </div>
            </div>
            
            <!-- Students Database Card -->
            <div class="card">
                <h2>👥 Students Database</h2>
                <div class="students-list" id="studentsList">
                    <p style="text-align: center; color: #999;">Loading students...</p>
                </div>
            </div>
            
            <!-- Analytics Dashboard -->
            <div class="card dashboard">
                <h2>📈 Analytics & Insights</h2>
                <div id="analytics">
                    <div class="chart-container">
                        <h3 style="margin-bottom: 15px;">Feature Importance</h3>
                        <div id="featureImportance"></div>
                    </div>
                    <div class="chart-container">
                        <h3 style="margin-bottom: 15px;">Database Statistics</h3>
                        <div id="statistics" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 15px;"></div>
                    </div>
                </div>
            </div>
        </div>
    </div>
    
    <script>
        // Load students on page load
        document.addEventListener('DOMContentLoaded', function() {
            loadStudents();
            loadAnalytics();
        });
        
        // Prediction form handler
        document.getElementById('predictionForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const loading = document.getElementById('loading');
            const result = document.getElementById('result');
            
            loading.classList.add('show');
            result.classList.remove('show');
            
            const studentData = {
                attendance_percentage: parseFloat(document.getElementById('attendance').value),
                assignment_score: parseFloat(document.getElementById('assignment').value),
                mid_term_score: parseFloat(document.getElementById('midterm').value),
                final_exam_score: parseFloat(document.getElementById('final').value),
                project_score: parseFloat(document.getElementById('project').value),
                participation_score: parseFloat(document.getElementById('participation').value),
                semester: parseFloat(document.getElementById('semester').value),
                total_credits: parseFloat(document.getElementById('credits').value)
            };
            
            try {
                const response = await fetch('/predict', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify(studentData)
                });
                
                const data = await response.json();
                
                const gpa = data.prediction;
                document.getElementById('predictedGPA').textContent = gpa.toFixed(2);
                
                // Determine status and risk
                let status, risk;
                if (gpa >= 3.7) {
                    status = 'Excellent';
                    risk = 'Very Low';
                } else if (gpa >= 3.3) {
                    status = 'Good';
                    risk = 'Low';
                } else if (gpa >= 2.7) {
                    status = 'Average';
                    risk = 'Medium';
                } else if (gpa >= 2.0) {
                    status = 'Below Average';
                    risk = 'High';
                } else {
                    status = 'Critical';
                    risk = 'Very High';
                }
                
                document.getElementById('status').textContent = status;
                document.getElementById('risk').textContent = risk;
                
                loading.classList.remove('show');
                result.classList.add('show');
            } catch (error) {
                alert('Error making prediction: ' + error.message);
                loading.classList.remove('show');
            }
        });
        
        // Load students from database
        async function loadStudents() {
            try {
                const response = await fetch('/get_students');
                const data = await response.json();
                
                const studentsList = document.getElementById('studentsList');
                
                if (data.students.length === 0) {
                    studentsList.innerHTML = '<p style="text-align: center; color: #999;">No students found</p>';
                    return;
                }
                
                studentsList.innerHTML = data.students.map(student => `
                    <div class="student-item">
                        <div class="student-name">${student.name}</div>
                        <div class="student-email">${student.email}</div>
                        <span class="student-gpa">GPA: ${student.cgpa.toFixed(2)}</span>
                    </div>
                `).join('');
            } catch (error) {
                console.error('Error loading students:', error);
            }
        }
        
        // Load analytics
        async function loadAnalytics() {
            try {
                const response = await fetch('/get_analytics');
                const data = await response.json();
                
                // Feature importance
                const importance = data.feature_importance;
                const importanceHTML = Object.entries(importance)
                    .sort((a, b) => b[1] - a[1])
                    .map(([feature, value]) => {
                        const percentage = (value * 100).toFixed(1);
                        return `
                            <div style="margin-bottom: 10px;">
                                <div style="font-weight: 500; margin-bottom: 5px;">${feature}</div>
                                <div style="width: 100%; height: 20px; background: #e0e0e0; border-radius: 3px; overflow: hidden;">
                                    <div style="height: 100%; width: ${percentage}%; background: linear-gradient(90deg, #667eea, #764ba2);"></div>
                                </div>
                                <div style="font-size: 0.85em; color: #666;">${percentage}%</div>
                            </div>
                        `;
                    }).join('');
                
                document.getElementById('featureImportance').innerHTML = importanceHTML;
                
                // Statistics
                const stats = data.statistics;
                const statsHTML = Object.entries(stats)
                    .map(([key, value]) => `
                        <div class="stat-item">
                            <div class="stat-label">${key}</div>
                            <div class="stat-value">${value}</div>
                        </div>
                    `).join('');
                
                document.getElementById('statistics').innerHTML = statsHTML;
            } catch (error) {
                console.error('Error loading analytics:', error);
            }
        }
    </script>
</body>
</html>
'''

def get_db_connection():
    """Create database connection"""
    conn = sqlite3.connect('student_data.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    """Serve the main page"""
    return render_template_string(HTML_TEMPLATE)

@app.route('/predict', methods=['POST'])
def predict():
    """Predict student performance"""
    data = request.json
    
    prediction = model.predict_performance(data)
    
    # Update database with prediction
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
            data.get('assignment_score'),
            data.get('mid_term_score'),
            data.get('final_exam_score'),
            data.get('project_score'),
            data.get('participation_score'),
            prediction,
            datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        ))
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Error updating database: {e}")
    
    return jsonify({'prediction': prediction})

@app.route('/get_students')
def get_students():
    """Get all students from database"""
    try:
        conn = get_db_connection()
        students = conn.execute('SELECT * FROM student_records').fetchall()
        conn.close()
        
        return jsonify({
            'students': [dict(student) for student in students]
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/get_analytics')
def get_analytics():
    """Get analytics data"""
    try:
        conn = get_db_connection()
        
        # Get statistics
        stats = conn.execute('''
            SELECT 
                COUNT(*) as total_students,
                ROUND(AVG(cgpa), 2) as avg_gpa,
                ROUND(MAX(cgpa), 2) as max_gpa,
                ROUND(MIN(cgpa), 2) as min_gpa
            FROM student_records
        ''').fetchone()
        
        conn.close()
        
        feature_importance = model.get_feature_importance()
        
        return jsonify({
            'feature_importance': feature_importance,
            'statistics': {
                'Total Students': dict(stats)['total_students'],
                'Average GPA': dict(stats)['avg_gpa'],
                'Highest GPA': dict(stats)['max_gpa'],
                'Lowest GPA': dict(stats)['min_gpa']
            }
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 STUDENT PERFORMANCE PREDICTION SYSTEM")
    print("="*60)
    print("\n✓ Flask server starting...")
    print("✓ Opening browser to: http://localhost:5000")
    print("✓ Press CTRL+C to stop the server\n")
    print("="*60 + "\n")
    
    app.run(debug=True, host='localhost', port=5000)
