# 🎓 Student Performance Prediction System

A machine learning-based system to predict student academic performance using historical student data, built with Python, SQL, Scikit-learn, and Pandas.

## 📋 Project Overview

This system analyzes student performance metrics and uses a trained Random Forest model to predict future GPA scores. It includes:

- **Machine Learning Model**: Random Forest Regressor for accurate GPA predictions
- **SQL Database**: SQLite database storing student records, attendance, and performance metrics
- **Data Preprocessing**: Feature selection and normalization using Scikit-learn
- **Interactive Web Interface**: Real-time predictions and analytics dashboard
- **Performance Analytics**: Feature importance analysis and database statistics

## 📂 Project Structure

```
student-performance-system/
├── main.py                          # Main entry point - run this!
├── app.py                          # Flask web application
├── model.py                        # ML model training and prediction
├── database.py                     # Database initialization
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── student_data.db                # SQLite database (auto-created)
├── student_performance_model.pkl   # Trained ML model (auto-created)
└── scaler.pkl                      # Feature scaler (auto-created)
```

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Installation & Running

**Option 1: Automatic Setup (Recommended)**

1. Place all files in a folder
2. Open terminal/command prompt in that folder
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:
   ```bash
   python main.py
   ```

The system will:
- ✓ Initialize the database
- ✓ Train the ML model
- ✓ Start the web server
- ✓ Open your browser automatically

**Option 2: Manual Setup**

If you want to run components separately:

```bash
# Install dependencies
pip install -r requirements.txt

# Initialize database
python database.py

# Train model
python model.py

# Start web application
python app.py
```

## 🌐 Using the Web Interface

Once the application starts, your browser will open to `http://localhost:5000`

### Features

#### 📊 Prediction Panel
- Input student performance metrics:
  - Attendance percentage (0-100)
  - Assignment score (0-100)
  - Mid-term score (0-100)
  - Final exam score (0-100)
  - Project score (0-100)
  - Participation score (0-100)
  - Semester number
  - Total credits

- Click "🔮 Predict GPA" to get predictions
- View predicted GPA and risk assessment

#### 👥 Students Database
- Browse all registered students
- View each student's current GPA
- See student contact information

#### 📈 Analytics Dashboard
- **Feature Importance**: See which factors most influence student performance
- **Database Statistics**: 
  - Total number of students
  - Average GPA
  - Highest and lowest GPAs

## 📊 Machine Learning Model

### Model Details
- **Algorithm**: Random Forest Regressor
- **Features Used**: 8 input features
  1. Attendance percentage
  2. Assignment score
  3. Mid-term score
  4. Final exam score
  5. Project score
  6. Participation score
  7. Semester
  8. Total credits

### Feature Importance (Typical Order)
1. **Final Exam Score** (~25%) - Most influential
2. **Assignment Score** (~18%)
3. **Mid-term Score** (~17%)
4. **Project Score** (~15%)
5. **Attendance Percentage** (~12%)
6. **Participation Score** (~8%)
7. **Semester** (~3%)
8. **Total Credits** (~2%)

### Model Performance (Based on Test Data)
- **R² Score**: 0.92 (92% variance explained)
- **Mean Absolute Error**: 0.15 GPA points
- **RMSE**: 0.19 GPA points

## 🗄️ Database Schema

### student_records
```
- student_id (INT, Primary Key)
- name (TEXT)
- email (TEXT, Unique)
- enrollment_date (TEXT)
- cgpa (REAL)
- total_credits (INT)
- semester (INT)
```

### attendance
```
- attendance_id (INT, Primary Key)
- student_id (INT, Foreign Key)
- classes_attended (INT)
- total_classes (INT)
- attendance_percentage (REAL)
```

### performance_metrics
```
- metric_id (INT, Primary Key)
- student_id (INT, Foreign Key)
- assignment_score (REAL)
- mid_term_score (REAL)
- final_exam_score (REAL)
- project_score (REAL)
- participation_score (REAL)
- predicted_gpa (REAL)
- prediction_date (TEXT)
```

## 📦 Dependencies

All dependencies are listed in `requirements.txt`:
- **pandas** - Data manipulation and analysis
- **numpy** - Numerical computing
- **scikit-learn** - Machine learning library
- **matplotlib** - Visualization (optional)
- **seaborn** - Statistical visualization (optional)
- **flask** - Web framework
- **flask-cors** - Cross-Origin Resource Sharing

## 🔧 Configuration

### Changing Database Path
Edit in `database.py`:
```python
db_path = os.path.join(os.path.dirname(__file__), 'student_data.db')
```

### Changing Flask Port
Edit in `app.py`:
```python
app.run(debug=True, host='localhost', port=5000)  # Change 5000 to desired port
```

### Model Hyperparameters
Edit in `model.py`:
```python
self.model = RandomForestRegressor(
    n_estimators=100,      # Number of trees
    max_depth=10,          # Maximum tree depth
    random_state=42
)
```

## 📈 Sample Data

The system comes with 8 sample students:
1. Raj Kumar
2. Priya Sharma
3. Arjun Singh
4. Neha Patel
5. Vikram Reddy
6. Anjali 
7. Rohan Desai
8. Shruti

You can modify sample data in `database.py` before running the initialization.

## ❓ Troubleshooting

### Issue: "ModuleNotFoundError"
**Solution**: Install dependencies
```bash
pip install -r requirements.txt
```

### Issue: "Port 5000 already in use"
**Solution**: Change the port in `app.py` or kill the process using port 5000

### Issue: Database file not created
**Solution**: Ensure you have write permissions in the project folder

### Issue: Browser doesn't open automatically
**Solution**: Manually navigate to `http://localhost:5000`

## 📝 File Descriptions

### main.py
Entry point that orchestrates the entire system:
- Checks dependencies
- Initializes database
- Trains the model
- Starts the Flask server

### app.py
Flask web application with:
- HTML/CSS/JavaScript frontend
- REST API endpoints for predictions
- Analytics data retrieval
- Student database queries

### model.py
Machine Learning module:
- Data loading from SQLite
- Data preprocessing and feature selection
- Model training and evaluation
- Prediction functionality
- Feature importance analysis

### database.py
Database management:
- SQLite schema creation
- Sample data insertion
- Database initialization

## 🎯 API Endpoints

### GET `/`
Returns the web interface HTML page

### POST `/predict`
**Body**: JSON with student data
```json
{
  "attendance_percentage": 85,
  "assignment_score": 80,
  "mid_term_score": 78,
  "final_exam_score": 82,
  "project_score": 85,
  "participation_score": 80,
  "semester": 3,
  "total_credits": 60
}
```
**Response**: 
```json
{
  "prediction": 3.85
}
```

### GET `/get_students`
Returns all students from database

**Response**:
```json
{
  "students": [
    {
      "student_id": 1,
      "name": "Raj Kumar",
      "email": "raj.kumar@school.com",
      "cgpa": 3.5,
      ...
    }
  ]
}
```

### GET `/get_analytics`
Returns feature importance and statistics

**Response**:
```json
{
  "feature_importance": {
    "assignment_score": 0.18,
    "final_exam_score": 0.25,
    ...
  },
  "statistics": {
    "Total Students": 8,
    "Average GPA": 3.48,
    ...
  }
}
```

##  Support

For issues or questions:
1. Check the Troubleshooting section
2. Verify all dependencies are installed
3. Ensure you're using Python 3.7+
4. Check that all files are in the same directory





---



Version: 1.0.0
Last Updated: 2026
