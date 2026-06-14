#!/usr/bin/env python3
"""
STUDENT PERFORMANCE PREDICTION SYSTEM
Main Entry Point - Initializes everything and starts the application

This script will:
1. Initialize the SQLite database with sample data
2. Train the ML model
3. Start the Flask web application
"""

import os
import sys
import webbrowser
from time import sleep
from database import init_database
from model import StudentPerformanceModel

def print_header():
    """Print application header"""
    print("\n" + "="*70)
    print(" "*15 + "STUDENT PERFORMANCE PREDICTION SYSTEM")
    print(" "*20 + "ML Project | Python, SQL, Scikit-learn, Pandas")
    print("="*70 + "\n")

def check_dependencies():
    """Check if all required packages are installed"""
    print("📋 Checking dependencies...")
    
    required_packages = [
        'pandas', 'numpy', 'sklearn', 'flask', 'flask_cors'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"   ✓ {package}")
        except ImportError:
            print(f"   ✗ {package}")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n❌ Missing packages: {', '.join(missing_packages)}")
        print("\n📌 Please run the following command to install dependencies:")
        print(f"\n   pip install -r requirements.txt\n")
        return False
    
    print("\n✅ All dependencies are installed!\n")
    return True

def main():
    """Main application flow"""
    
    print_header()
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Step 1: Initialize Database
    print("─" * 70)
    print("STEP 1: Initializing Database")
    print("─" * 70)
    try:
        init_database()
        print("\n✅ Database initialization successful!\n")
    except Exception as e:
        print(f"\n❌ Database initialization failed: {e}\n")
        sys.exit(1)
    
    # Step 2: Train ML Model
    print("─" * 70)
    print("STEP 2: Training Machine Learning Model")
    print("─" * 70)
    try:
        model = StudentPerformanceModel()
        model.train_model()
        print("\n✅ Model training successful!\n")
    except Exception as e:
        print(f"\n❌ Model training failed: {e}\n")
        sys.exit(1)
    
    # Step 3: Start Flask Application
    print("─" * 70)
    print("STEP 3: Starting Flask Application")
    print("─" * 70)
    print("\n🚀 Initializing web server...\n")
    
    print("="*70)
    print("\n✅ SYSTEM READY!")
    print("\n📊 Web Application Details:")
    print("   • URL: http://localhost:5000")
    print("   • Status: Running")
    print("   • Features:")
    print("     - 🔮 Real-time GPA Prediction")
    print("     - 👥 Student Database")
    print("     - 📈 Performance Analytics")
    print("     - 🎯 Feature Importance Analysis\n")
    print("="*70)
    
    print("\n⏳ Starting web server in 2 seconds...")
    print("📂 Opening browser window automatically...\n")
    print("─" * 70)
    
    # Try to open browser after a short delay
    def open_browser():
        sleep(2)
        try:
            webbrowser.open('http://localhost:5000')
        except:
            pass
    
    # Import and run Flask app in a separate thread
    import threading
    browser_thread = threading.Thread(target=open_browser, daemon=True)
    browser_thread.start()
    
    # Run Flask app
    try:
        from app import app
        app.run(debug=False, host='localhost', port=5000, use_reloader=False)
    except Exception as e:
        print(f"\n❌ Error starting Flask server: {e}\n")
        sys.exit(1)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n" + "="*70)
        print("⏹️  Application stopped by user")
        print("="*70 + "\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")
        sys.exit(1)
