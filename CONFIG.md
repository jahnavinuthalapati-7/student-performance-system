# ⚙️ Configuration & System Information

## 📋 System Configuration

### Python Environment
```
Required Version: Python 3.7+
Tested Version: Python 3.10
Package Manager: pip
Virtual Environment: Optional (not required)
```

### Database Configuration
```
Type: SQLite
Location: student_data.db (same folder as main.py)
Auto-creation: Yes (created on first run)
Sample Data: 8 students
Size: ~50-100 KB (after initialization)
```

### Web Server Configuration
```
Framework: Flask
Host: localhost
Port: 5000
Debug Mode: False (production)
Auto-reload: Disabled
```

### Machine Learning Configuration
```
Algorithm: Random Forest Regressor
Train-Test Split: 80-20
Random State: 42 (for reproducibility)
Number of Trees: 100
Max Tree Depth: 10
Features Used: 8
Target Variable: predicted_gpa (0-4.0 scale)
```

---

## 🔧 Customizable Settings

### 1. Database Location
**File**: `database.py`
**Line**: ~17

```python
# BEFORE
db_path = os.path.join(os.path.dirname(__file__), 'student_data.db')

# AFTER (example)
db_path = '/custom/path/student_data.db'
```

### 2. Web Server Port
**File**: `app.py`
**Line**: ~143

```python
# BEFORE
if __name__ == '__main__':
    app.run(debug=False, host='localhost', port=5000)

# AFTER (change port to 5001)
if __name__ == '__main__':
    app.run(debug=False, host='localhost', port=5001)
```

### 3. ML Model Parameters
**File**: `model.py`
**Line**: ~97

```python
# BEFORE
self.model = RandomForestRegressor(
    n_estimators=100,
    max_depth=10,
    random_state=42,
    n_jobs=-1
)

# AFTER (increase trees to 200, depth to 15)
self.model = RandomForestRegressor(
    n_estimators=200,      # Changed from 100
    max_depth=15,          # Changed from 10
    random_state=42,
    n_jobs=-1
)
```

### 4. Debug Mode
**File**: `app.py`
**Line**: ~143

```python
# For development (auto-reload on code change)
app.run(debug=True, host='localhost', port=5000)

# For production (no auto-reload)
app.run(debug=False, host='localhost', port=5000)
```

### 5. Sample Student Data
**File**: `database.py`
**Lines**: ~58-65

```python
sample_students = [
    ('Name', 'email@school.com', '2023-01-15', 3.5, 60, 3),
    # Add or modify students here
    # Format: (name, email, enrollment_date, cgpa, total_credits, semester)
]
```

### 6. Sample Performance Data
**File**: `database.py`
**Lines**: ~77-84

```python
sample_metrics = [
    (student_id, assignment, midterm, final, project, participation, gpa, date),
    # Add or modify performance records here
]
```

---

## 🌐 Network Configuration

### Local Network Only (Default)
```python
app.run(host='localhost', port=5000)
```
- Access from: Same computer only
- URL: http://localhost:5000

### Accessible from Network
```python
app.run(host='0.0.0.0', port=5000)
```
- Access from: Any computer on network
- URL: http://YOUR_COMPUTER_IP:5000
- Find IP: `ipconfig` (Windows) or `ifconfig` (Mac/Linux)

---

## 📊 Model Feature Details

### Input Features (8 total)
```
1. attendance_percentage   - Range: 0-100
2. assignment_score        - Range: 0-100
3. mid_term_score          - Range: 0-100
4. final_exam_score        - Range: 0-100
5. project_score           - Range: 0-100
6. participation_score     - Range: 0-100
7. semester                - Range: 1-6
8. total_credits           - Range: 0-999
```

### Output
```
predicted_gpa              - Range: 0.0-4.0 (standard GPA scale)
```

### Feature Scaling
```
Method: StandardScaler
Mean: Calculated from training data
Std Dev: Calculated from training data
Applied to: All numeric features
Saved in: scaler.pkl
```

---

## 🗄️ Database Schema Details

### Table: student_records
```sql
CREATE TABLE student_records (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    enrollment_date TEXT,
    cgpa REAL,
    total_credits INTEGER,
    semester INTEGER
);
```

### Table: attendance
```sql
CREATE TABLE attendance (
    attendance_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    classes_attended INTEGER,
    total_classes INTEGER,
    attendance_percentage REAL,
    FOREIGN KEY (student_id) REFERENCES student_records(student_id)
);
```

### Table: performance_metrics
```sql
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
);
```

---

## 📦 Dependencies Configuration

### Core Dependencies
```
pandas==2.0.3              # Data manipulation
numpy==1.24.3              # Numerical computing
scikit-learn==1.3.0        # ML algorithms
```

### Web Dependencies
```
flask==2.3.2               # Web framework
flask-cors==4.0.0          # Cross-origin support
```

### Database
```
sqlite3                    # Built-in Python module
```

### Optional (for advanced features)
```
matplotlib==3.7.2          # Plotting
seaborn==0.12.2            # Statistical visualization
```

---

## 🚀 Performance Optimization

### For Faster Predictions
- Reduce number of decision trees in RandomForestRegressor
- Reduce max_depth parameter
- Use n_jobs=-1 for parallel processing (default)

### For Better Accuracy
- Increase number of decision trees (100 → 200)
- Increase max_depth (10 → 15)
- Add more training data
- Tune hyperparameters

### For Memory Optimization
- Reduce batch size in data loading
- Use smaller datasets
- Disable debug mode in Flask

---

## 🔐 Security Considerations

### Current Setup (Development)
- No authentication
- Local access only (by default)
- Debug mode off
- No HTTPS

### For Production Deployment
1. **Authentication**: Add login system
2. **HTTPS**: Enable SSL/TLS certificates
3. **Environment Variables**: Store sensitive data
4. **Input Validation**: Validate all user inputs
5. **Rate Limiting**: Prevent abuse
6. **Database Security**: Use strong passwords

---

## 📈 Monitoring & Logging

### Console Output
The application prints:
- Initialization status
- Database operations
- Model training progress
- Prediction requests
- Errors and warnings

### No Log Files Created
By default, no log files are created.

### Enable Logging (Optional)
Add to `app.py`:
```python
import logging

logging.basicConfig(
    filename='app.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
```

---

## 🔄 Reset & Clean Up

### Reset Database Only
```
# Delete this file:
student_data.db
# Then run: python database.py
```

### Reset Model Only
```
# Delete these files:
student_performance_model.pkl
scaler.pkl
# Then run: python model.py
```

### Complete Reset
```
# Delete these files:
student_data.db
student_performance_model.pkl
scaler.pkl
__pycache__/ (folder)
.pytest_cache/ (folder)

# Then run: python main.py
```

---

## ⚙️ Advanced Configuration

### Train/Test Split Ratio
**File**: `model.py`
**Line**: ~55
```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42  # 0.2 = 20% test, 80% train
)
```

### Random State (Reproducibility)
Change `random_state=42` to any number for different results, or remove for random results.

### Number of Workers (Parallel Processing)
**File**: `model.py`
**Line**: ~99
```python
self.model = RandomForestRegressor(
    n_jobs=-1  # -1 uses all CPU cores, 1 uses single core
)
```

---

## 🔍 Monitoring Resource Usage

### Check Database Size
```
# Linux/Mac
ls -lh student_data.db

# Windows
dir student_data.db
```

### Check Model Size
```
# Linux/Mac
ls -lh student_performance_model.pkl

# Windows
dir student_performance_model.pkl
```

### Monitor Running Process
```
# Linux/Mac
top           # Shows all processes
ps aux | grep python

# Windows
tasklist | findstr python
```

---

## 📞 Getting Configuration Help

1. Check this file for your specific setting
2. Review the comments in the source code
3. Check README.md for detailed documentation
4. Check SETUP_GUIDE.md for setup-specific issues

---

**Last Updated**: 2026
**Version**: 1.0.0
