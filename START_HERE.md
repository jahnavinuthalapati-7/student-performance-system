# 🚀 QUICK START - READ THIS FIRST!

## ⚡ Super Quick Start (30 seconds)

### Windows
1. Double-click **`run.bat`**
2. Wait for browser to open
3. Done! 🎉

### macOS / Linux
1. Open Terminal in this folder
2. Run: `./run.sh`
3. Wait for browser to open
4. Done! 🎉

---

## 📌 Before You Start

Make sure you have:
- ✅ Python 3.7 or higher installed
- ✅ All project files in the same folder
- ✅ Internet connection (for initial setup)

Check Python:
```
python --version    (Windows)
python3 --version   (macOS/Linux)
```

---

## 🎯 What Happens When You Run

The system will automatically:

1. **✓ Check dependencies** - Verify all packages are installed
2. **✓ Initialize database** - Create sample student data
3. **✓ Train ML model** - Train the prediction model
4. **✓ Start web server** - Launch Flask application
5. **✓ Open browser** - Go to http://localhost:5000

**Total time: ~1-2 minutes**

---

## 📂 Important Files

| To Do This | Use This File |
|-----------|---------------|
| **Start the app** (recommended) | `main.py` or `run.bat` / `run.sh` |
| Setup instructions | `SETUP_GUIDE.md` |
| Complete documentation | `README.md` |
| Just the web interface | `app.py` |
| Just setup database | `database.py` |
| Just train model | `model.py` |
| Install dependencies | Run `pip install -r requirements.txt` |

---

## ✅ First Time Setup (5 minutes)

### Step 1: Install Dependencies
```
pip install -r requirements.txt
```

### Step 2: Run Application
**Windows**:
```
python main.py
```

**macOS/Linux**:
```
python3 main.py
```

### Step 3: Open Browser
Go to: **http://localhost:5000**

---

## 🎓 System Features

Once running, you can:

✨ **Predict GPA**
- Input student performance metrics
- Get real-time GPA prediction
- See risk assessment

👥 **View Students**
- Browse all registered students
- See their GPAs
- View contact information

📊 **Analytics**
- Feature importance analysis
- Database statistics
- Model performance metrics

---

## 🆘 If Something Goes Wrong

**Error: "ModuleNotFoundError"**
```
pip install -r requirements.txt
```

**Error: "Python not found"**
1. Install Python from https://python.org
2. Add Python to PATH
3. Restart VS Code

**Error: "Port 5000 already in use"**
- Close other applications using that port
- OR edit `app.py` to use port 5001

**Browser doesn't open**
- Manually go to http://localhost:5000

**See SETUP_GUIDE.md for more help!**

---

## 🎬 Running in VS Code

1. Open this folder in VS Code
2. Press **Ctrl+Shift+B** (or **Cmd+Shift+B** on Mac)
3. Select "Run Application (Complete Setup)"
4. Wait for browser to open

---

## 📊 Project Structure

```
📁 student-performance-system/
├── 🚀 main.py          ← START HERE!
├── 🌐 app.py           (Web application)
├── 🤖 model.py         (ML model)
├── 🗄️ database.py      (Database setup)
├── 📦 requirements.txt  (Dependencies)
├── 📄 README.md        (Full documentation)
├── 📖 SETUP_GUIDE.md   (Detailed setup)
├── 🖥️ run.bat          (Windows startup)
├── 🐚 run.sh           (Mac/Linux startup)
└── ⚙️ tasks.json       (VS Code config)
```

---

## 🎯 Next Steps

1. **Run the application** using one of the methods above
2. **Make a prediction** using the web interface
3. **Check analytics** to see feature importance
4. **Browse students** in the database
5. **Read README.md** for detailed documentation

---

## ✨ You're All Set!

The system is ready to run. Just execute:
- **Windows**: `run.bat` or `python main.py`
- **macOS/Linux**: `./run.sh` or `python3 main.py`

Browser will open to: **http://localhost:5000**

**Questions? Check SETUP_GUIDE.md or README.md**

---

**Happy Learning! 🎓**
