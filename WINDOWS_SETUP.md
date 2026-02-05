# WINDOWS SETUP GUIDE - AI Cyber Defense
## Quick Setup for Tomorrow's Presentation

---

## STEP 1: Transfer Project Files

### Option A: Using Git (Recommended)
1. Open Command Prompt or PowerShell on Windows laptop
2. Navigate to where you want the project:
   ```cmd
   cd C:\Users\YourName\Documents
   ```
3. Clone the repository:
   ```cmd
   git clone https://github.com/badboy17official/Ai-defense-prototype-v1.git
   cd Ai-defense-prototype-v1
   ```

### Option B: Copy Files Directly
1. Copy the entire `ai-cyber-defense` folder to USB drive
2. Paste it on Windows laptop (e.g., `C:\Users\YourName\Documents\ai-cyber-defense`)
3. Open folder in File Explorer

---

## STEP 2: Install Python (If Not Installed)

1. Check if Python is installed:
   - Open Command Prompt
   - Type: `python --version`
   - If you see "Python 3.x.x" → Skip to Step 3
   
2. If not installed:
   - Go to: https://www.python.org/downloads/
   - Download Python 3.10 or higher
   - Run installer
   - **IMPORTANT**: Check "Add Python to PATH" during installation
   - Click "Install Now"

---

## STEP 3: Open Project Folder

1. Open Command Prompt (search "cmd" in Start menu)
2. Navigate to project:
   ```cmd
   cd C:\Users\YourName\Documents\ai-cyber-defense
   ```
   (Replace with your actual path)

---

## STEP 4: Create Virtual Environment

```cmd
python -m venv venv
```

Wait 1-2 minutes for it to complete.

---

## STEP 5: Activate Virtual Environment

```cmd
venv\Scripts\activate
```

You should see `(venv)` appear at the start of your command line.

---

## STEP 6: Install Dependencies

```cmd
pip install fastapi uvicorn scikit-learn numpy pandas pydantic requests
```

**This will take 3-5 minutes.** Wait for it to complete.

---

## STEP 7: Start the Server

```cmd
python main.py
```

**Expected Output:**
```
[INFO] Trained Isolation Forest on 8 log entries
[INFO] Starting Threat Detection API...
[INFO] API will be available at http://127.0.0.1:8000
[INFO] Interactive docs at http://127.0.0.1:8000/docs
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
```

✅ **SERVER IS RUNNING!** Keep this window open.

---

## STEP 8: Test It Works

1. Open a **NEW** Command Prompt window
2. Navigate to project:
   ```cmd
   cd C:\Users\YourName\Documents\ai-cyber-defense
   venv\Scripts\activate
   ```
3. Run test:
   ```cmd
   python test_api.py
   ```

**Expected Result:**
```
✓ All tests completed successfully!
```

✅ **IT'S WORKING!**

---

## STEP 9: Open Browser Interface (For Demo)

1. Open your web browser (Chrome, Firefox, Edge)
2. Go to: **http://127.0.0.1:8000/docs**
3. You'll see a beautiful interactive API interface

---

## FOR TOMORROW'S PRESENTATION

### Starting the Demo:

**Option 1 - Easy Way (Double-click):**
1. Double-click `start.bat` file
2. Wait for server to start
3. Open browser to http://127.0.0.1:8000/docs

**Option 2 - Command Line:**
1. Open Command Prompt
2. Run these commands:
   ```cmd
   cd C:\Users\YourName\Documents\ai-cyber-defense
   venv\Scripts\activate
   python main.py
   ```

### Demo Scenarios:

Read the **DEMO_GUIDE.md** file for complete presentation instructions.

**Quick Demo Commands:**

**Test 1 - Normal Traffic (Safe):**
```cmd
curl -X POST http://127.0.0.1:8000/analyze -H "Content-Type: application/json" -d "{\"packet_count\": 100, \"port\": 443, \"duration\": 5, \"byte_rate\": 1200, \"unusual_payload\": 0}"
```

**Test 2 - Attack Traffic (Threat):**
```cmd
curl -X POST http://127.0.0.1:8000/analyze -H "Content-Type: application/json" -d "{\"packet_count\": 15000, \"port\": 31337, \"duration\": 200, \"byte_rate\": 75000, \"unusual_payload\": 1}"
```

**Better: Use the browser interface at http://127.0.0.1:8000/docs** - it's visual!

---

## TROUBLESHOOTING ON WINDOWS

### Problem: "python is not recognized"
**Solution:**
- Restart Command Prompt after installing Python
- OR use: `py` instead of `python`
- OR add Python to PATH manually in System Settings

### Problem: "Cannot activate virtual environment"
**Solution:**
Try this instead:
```cmd
venv\Scripts\activate.bat
```

### Problem: PowerShell execution policy error
**Solution:**
Open PowerShell as Administrator and run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Problem: Port 8000 is already in use
**Solution:**
1. Close all Command Prompt windows
2. Open Task Manager (Ctrl+Shift+Esc)
3. End any "python.exe" processes
4. Try again

### Problem: "pip is not recognized"
**Solution:**
```cmd
python -m pip install --upgrade pip
```

### Problem: Installation is very slow
**Solution:**
- This is normal on Windows for these packages
- Be patient, it will complete (5-10 minutes max)
- Make sure you have internet connection

---

## QUICK CHECKLIST FOR TOMORROW

**Tonight Before Bed:**
- [ ] Transfer project to Windows laptop
- [ ] Install Python (if needed)
- [ ] Create virtual environment
- [ ] Install all dependencies
- [ ] Test that `python main.py` starts successfully
- [ ] Test that `python test_api.py` passes
- [ ] Open http://127.0.0.1:8000/docs in browser - make sure it loads
- [ ] Charge laptop fully!

**Tomorrow Before Presentation:**
- [ ] Start server: `python main.py`
- [ ] Open browser to http://127.0.0.1:8000/docs
- [ ] Have DEMO_GUIDE.md open for reference
- [ ] Prepare 3 example scenarios (from DEMO_GUIDE.md)

---

## DEMO FLOW (5 MINUTES)

1. **Show the browser interface** (30 seconds)
   - Open http://127.0.0.1:8000/docs
   - Explain: "This is our AI threat detection API"

2. **Test Normal Traffic** (1 minute)
   - Click on "POST /analyze"
   - Try it out with normal traffic data
   - Show: "System says it's safe"

3. **Test Attack Traffic** (1 minute)
   - Use suspicious traffic data
   - Show: "HIGH severity threat detected!"

4. **Explain the Tech** (2 minutes)
   - Machine Learning (Isolation Forest)
   - Detects anomalies vs normal patterns
   - Real-time API for security systems

5. **Q&A** (1 minute)

---

## WHAT TO SAY

**Opening:**
"I've built an AI-powered network threat detection system that uses machine learning to identify malicious network traffic in real-time."

**During Demo:**
"Unlike traditional firewalls that use signature-based detection, this system learns what normal traffic looks like and flags anything unusual - even zero-day attacks it's never seen before."

**Technical Points:**
- Uses Isolation Forest ML algorithm
- Analyzes 5 network features
- Classifies threats by severity (5 levels)
- REST API - can integrate with any security system
- Lightweight - runs on any laptop

---

## FILES ON YOUR LAPTOP

**Essential files you need:**
- ✅ main.py (server)
- ✅ threat_detector.py (ML model)
- ✅ test_api.py (testing)
- ✅ requirements.txt (dependencies)
- ✅ DEMO_GUIDE.md (full presentation guide)
- ✅ start.bat (quick start script)

**You DON'T need to transfer:**
- ❌ venv/ folder (will create new on Windows)
- ❌ __pycache__/ (auto-generated)

---

## IF SOMETHING GOES WRONG

**Keep calm!** The project works. If there's an issue tomorrow:

1. Close all windows
2. Open fresh Command Prompt
3. Run these exact commands:
   ```cmd
   cd C:\path\to\ai-cyber-defense
   venv\Scripts\activate
   python main.py
   ```

If that doesn't work, show the test results from `test_api.py` instead.

---

## BACKUP PLAN

If live demo fails:
1. Show test results (copy/paste output from test_api.py)
2. Explain the code in main.py and threat_detector.py
3. Walk through the API documentation
4. Show the DEMO_GUIDE.md scenarios

---

## REMEMBER

✅ The project WORKS - you tested it on Linux
✅ It's just Python - same on Windows
✅ Worst case: run from Command Prompt live
✅ You have complete documentation (DEMO_GUIDE.md)

**Good luck tomorrow! You've got this!** 🚀

---

## ONE-LINER COMMANDS FOR QUICK SETUP

If you're in a hurry, copy and paste these one by one:

```cmd
cd C:\Users\YourName\Documents\ai-cyber-defense
python -m venv venv
venv\Scripts\activate
pip install fastapi uvicorn scikit-learn numpy pandas pydantic requests
python main.py
```

Then in browser: http://127.0.0.1:8000/docs
