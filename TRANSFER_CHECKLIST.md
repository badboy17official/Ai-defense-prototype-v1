# CHECKLIST: Transfer to New Laptop

## Before Transfer
- [ ] Copy entire `ai-cyber-defense` folder to USB/cloud storage
- [ ] OR push to Git repository: `git push origin main`

## On New Laptop

### 1. System Check
- [ ] Python 3.8+ installed? Check: `python --version` or `python3 --version`
- [ ] Terminal/Command prompt access available?
- [ ] Internet connection active?

### 2. Get Project Files
- [ ] Copy folder from USB to desired location
- [ ] OR clone from Git: `git clone <repo-url>`
- [ ] Navigate to folder: `cd ai-cyber-defense`

### 3. Setup Environment
- [ ] Create virtual environment: `python3 -m venv venv`
- [ ] Activate it: `source venv/bin/activate` (Linux/Mac) or `venv\Scripts\activate` (Windows)
- [ ] See `(venv)` in terminal prompt?

### 4. Install Dependencies
- [ ] Run: `pip install fastapi uvicorn scikit-learn numpy pandas pydantic requests`
- [ ] Wait 2-5 minutes for installation
- [ ] Verify: `python -c "import fastapi; print('OK')"`

### 5. Start Server
- [ ] Run: `python main.py`
- [ ] See "Uvicorn running on http://127.0.0.1:8000"?
- [ ] Keep this terminal open!

### 6. Test It Works
- [ ] Open new terminal
- [ ] Activate venv again: `source venv/bin/activate`
- [ ] Run: `python test_api.py`
- [ ] See "✓ All tests completed successfully!"?

### 7. Access API
- [ ] Open browser: http://127.0.0.1:8000/docs
- [ ] Try the interactive interface
- [ ] Test analyzing a log entry

## Done! ✓

Your AI Cyber Defense is now running on the new laptop.

---

## Quick Fix Commands

**If Python 3 not found:**
```bash
sudo apt install python3 python3-venv python3-pip  # Ubuntu/Debian
brew install python3                                 # Mac
# Windows: Download from python.org
```

**If virtual environment fails:**
```bash
pip install virtualenv
virtualenv venv
```

**If port 8000 busy:**
Edit `main.py` line 238, change port to 8001 or 8080

**If tests fail:**
Check server is running in another terminal first

---

## One-Line Setup (Linux/Mac)

If you're experienced, just run:
```bash
python3 -m venv venv && source venv/bin/activate && pip install fastapi uvicorn scikit-learn numpy pandas pydantic requests && python main.py
```

---

## Files to Transfer

**Essential (must transfer):**
- main.py
- threat_detector.py
- test_api.py
- data_utils.py
- train_model.py

**Optional but helpful:**
- README.md
- INSTALLATION.md (this file)
- QUICKREF.txt
- start.sh
- requirements.txt

**Don't need to transfer:**
- venv/ (will recreate on new laptop)
- __pycache__/ (auto-generated)
- .git/ (unless using git)
