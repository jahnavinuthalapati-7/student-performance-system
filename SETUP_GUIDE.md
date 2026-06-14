# 🚀 Complete Setup Guide

## System Requirements

- **Python**: 3.7 or higher
- **RAM**: Minimum 2GB
- **Disk Space**: 500MB
- **OS**: Windows, macOS, or Linux

## 📋 Step-by-Step Setup

### ⚙️ Step 1: Install Python (if not already installed)

#### Windows
1. Visit https://www.python.org/downloads/
2. Download Python 3.10 or higher
3. Run the installer
4. **⚠️ IMPORTANT**: Check the box "Add Python to PATH"
5. Click "Install Now"
6. Verify installation:
   ```
   python --version
   ```

#### macOS
1. Install Homebrew (if not installed):
   ```
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```
2. Install Python:
   ```
   brew install python3
   ```
3. Verify:
   ```
   python3 --version
   ```

#### Linux (Ubuntu/Debian)
```
sudo apt update
sudo apt install python3 python3-pip
python3 --version
```

### 📂 Step 2: Extract Project Files

1. Extract all project files to a folder (e.g., `student-performance-system`)
2. Make note of the folder path

### 💻 Step 3: Open in VS Code

#### Option A: Using VS Code File Menu
1. Open VS Code
2. File → Open Folder
3. Select the project folder
4. Click "Open"

#### Option B: Using Command Line
```
# Navigate to project folder
cd /path/to/student-performance-system

# Open in VS Code
code .
```

### 📦 Step 4: Install Dependencies

#### Windows
1. Open Terminal in VS Code (View → Terminal or Ctrl+`)
2. Copy and paste:
   ```
   pip install -r requirements.txt
   ```
3. Wait for installation to complete

#### macOS / Linux
1. Open Terminal in VS Code
2. Copy and paste:
   ```
   pip3 install -r requirements.txt
   ```
3. Wait for installation to complete

### 🚀 Step 5: Run the Application

#### Option A: Using Run Scripts (Easiest)

**Windows**: 
- Double-click `run.bat`
- Or in Terminal:
  ```
  run.bat
  ```

**macOS/Linux**:
- In Terminal:
  ```
  chmod +x run.sh
  ./run.sh
  ```

#### Option B: Using VS Code Tasks
1. Press `Ctrl+Shift+B` (or `Cmd+Shift+B` on Mac)
2. Select "Run Application (Complete Setup)"
3. Wait for the system to initialize and start

#### Option C: Manual Commands

**Windows**:
```
python main.py
```

**macOS/Linux**:
```
python3 main.py
```

### ✅ Step 6: Access the Application

After running, you should see:
```
======================================================================
✅ SYSTEM READY!

📊 Web Application Details:
   • URL: http://localhost:5000
   • Status: Running
   • Features:
     - 🔮 Real-time GPA Prediction
     - 👥 Student Database
     - 📈 Performance Analytics
     - 🎯 Feature Importance Analysis

======================================================================
```

1. Your browser will open automatically, OR
2. Manually navigate to: `http://localhost:5000`

## 🎯 Using the Application

### Making a Prediction
1. Fill in the student performance metrics
2. Click "🔮 Predict GPA"
3. View the predicted GPA and risk assessment

### Viewing Students
1. Check the "Students Database" panel on the right
2. Browse all registered students
3. View their current GPA

### Analytics
1. See "Feature Importance" - which factors matter most
2. View database statistics
3. Understand model performance

## ⛔ Troubleshooting

### Error: "python is not recognized"
**Cause**: Python not added to PATH
**Solution**:
1. Reinstall Python
2. Check "Add Python to PATH" during installation
3. Restart VS Code

### Error: "ModuleNotFoundError: No module named 'pandas'"
**Cause**: Dependencies not installed
**Solution**:
```
# Windows
pip install -r requirements.txt

# macOS/Linux
pip3 install -r requirements.txt
```

### Error: "Port 5000 already in use"
**Cause**: Another application using port 5000
**Solution**: 
- Option 1: Close the other application
- Option 2: Edit `app.py` line 145 and change port number
  ```python
  app.run(debug=False, host='localhost', port=5001)  # Changed to 5001
  ```

### Browser doesn't open automatically
**Solution**:
1. Manually open: `http://localhost:5000`
2. Check terminal for errors

### Database not created
**Cause**: Permission issues
**Solution**:
1. Ensure project folder has write permissions
2. Try running as Administrator (Windows)

### Model training fails
**Cause**: Corrupted database or missing data
**Solution**:
1. Delete `student_data.db` if it exists
2. Run `database.py` to recreate it
3. Run `model.py` to retrain

## 🔧 Customization

### Change Database Location
Edit `database.py`:
```python
db_path = os.path.join(os.path.dirname(__file__), 'student_data.db')
# Change to your desired path
```

### Change Web Server Port
Edit `app.py` (last line):
```python
app.run(debug=False, host='localhost', port=5000)  # Change 5000
```

### Add Custom Student Data
Edit `database.py`, modify `sample_students`:
```python
sample_students = [
    ('Your Name', 'your.email@school.com', '2023-01-15', 3.5, 60, 3),
    # Add more students here
]
```

## 📚 File Descriptions

| File | Purpose |
|------|---------|
| `main.py` | Main entry point - run this! |
| `app.py` | Flask web application |
| `model.py` | ML model training & predictions |
| `database.py` | Database initialization |
| `requirements.txt` | Python dependencies |
| `run.bat` | Windows startup script |
| `run.sh` | Mac/Linux startup script |
| `tasks.json` | VS Code configuration |
| `README.md` | Complete documentation |

## 🎓 What Gets Created Automatically

After first run, these files are created:
- `student_data.db` - SQLite database with sample data
- `student_performance_model.pkl` - Trained ML model
- `scaler.pkl` - Feature scaler

These files can be safely deleted to reset the system.

## 🌐 Network Access

The application runs on `localhost:5000` by default (local access only).

To access from other computers on your network:
1. Edit `app.py` line 145:
   ```python
   app.run(debug=False, host='0.0.0.0', port=5000)
   ```
2. Find your computer's IP address:
   - Windows: `ipconfig` in Command Prompt
   - macOS/Linux: `ifconfig` in Terminal
3. Access from other computer: `http://YOUR_IP:5000`

## 📞 Getting Help

1. **Check the README.md** - Comprehensive documentation
2. **Check the troubleshooting section above**
3. **Verify all dependencies**: `pip list`
4. **Check Python version**: `python --version` (should be 3.7+)

## ✨ First Time Setup Checklist

- [ ] Python 3.7+ installed
- [ ] Project files extracted
- [ ] Project opened in VS Code
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Application started (`python main.py`)
- [ ] Browser opened to `http://localhost:5000`
- [ ] Database created (`student_data.db` file exists)
- [ ] Model trained (see console output)
- [ ] Can make predictions successfully

## 🎉 You're All Set!

Once you see the dashboard at `http://localhost:5000`, the system is fully operational:
- ✅ Database with sample students
- ✅ Trained ML model
- ✅ Interactive web interface
- ✅ Analytics dashboard
- ✅ Real-time predictions

**Enjoy exploring the Student Performance Prediction System!**

---

Need help? Refer to the README.md file for more detailed information about the system architecture and features.
