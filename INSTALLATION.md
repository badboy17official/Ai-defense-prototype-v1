# AI Cyber Defense - Installation & Setup Guide

## Prerequisites

Before you begin, ensure you have:
- **Python 3.8 or higher** installed
- **Internet connection** (for downloading dependencies)
- **Terminal/Command Prompt** access

---

## Step-by-Step Installation

### Step 1: Transfer Project Files

Copy the entire `ai-cyber-defense` folder to your new laptop.

```bash
# Example: Using USB, cloud storage, or git
git clone <your-repo-url>
# OR just copy the folder directly
```

### Step 2: Navigate to Project Directory

Open a terminal and navigate to the project folder:

```bash
cd /path/to/ai-cyber-defense
```

### Step 3: Create Virtual Environment

Create an isolated Python environment:

**On Linux/Mac:**
```bash
python3 -m venv venv
```

**On Windows:**
```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

Activate the virtual environment:

**On Linux/Mac:**
```bash
source venv/bin/activate
```

**On Windows (Command Prompt):**
```bash
venv\Scripts\activate.bat
```

**On Windows (PowerShell):**
```bash
venv\Scripts\Activate.ps1
```

You should see `(venv)` appear at the start of your terminal prompt.

### Step 5: Install Dependencies

Install all required Python packages:

```bash
pip install fastapi uvicorn scikit-learn numpy pandas pydantic requests
```

This will install:
- `fastapi` - Web framework for the API
- `uvicorn` - ASGI server to run the API
- `scikit-learn` - Machine learning library
- `numpy` - Numerical computing
- `pandas` - Data manipulation
- `pydantic` - Data validation
- `requests` - HTTP library (for testing)

**Installation may take 2-5 minutes depending on your internet speed.**

### Step 6: Verify Installation

Check that all packages are installed correctly:

```bash
python -c "import fastapi, uvicorn, sklearn, numpy, pandas, pydantic; print('✓ All dependencies installed!')"
```

You should see: `✓ All dependencies installed!`

### Step 7: Start the API Server

Run the application:

```bash
python main.py
```

You should see output like:
```
[INFO] Trained Isolation Forest on 8 log entries
[INFO] Starting Threat Detection API...
[INFO] API will be available at http://127.0.0.1:8000
[INFO] Interactive docs at http://127.0.0.1:8000/docs
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started server process [12345]
INFO:     Application startup complete.
```

**The server is now running!** Keep this terminal open.

### Step 8: Test the API

Open a **new terminal** (keep the server running in the first one), activate the virtual environment again, and run:

```bash
source venv/bin/activate  # On Windows: venv\Scripts\activate
python test_api.py
```

You should see test results showing threat detection working correctly.

---

## Alternative: Quick Start Script

If you're on Linux/Mac, you can use the automated startup script:

```bash
chmod +x start.sh
./start.sh
```

This script automatically:
- Creates virtual environment (if needed)
- Installs dependencies (if needed)
- Starts the API server

---

## Accessing the API

Once the server is running, you can access:

### 1. **Interactive Documentation**
Open your web browser and visit:
```
http://127.0.0.1:8000/docs
```

This provides a visual interface to test all API endpoints.

### 2. **API Endpoints**
- Health Check: `http://127.0.0.1:8000/health`
- Analyze Single Log: `http://127.0.0.1:8000/analyze` (POST)
- Batch Analysis: `http://127.0.0.1:8000/analyze/batch` (POST)
- Statistics: `http://127.0.0.1:8000/stats` (GET)

### 3. **Command Line Testing**

**Check if API is running:**
```bash
curl http://127.0.0.1:8000/health
```

**Analyze suspicious traffic:**
```bash
curl -X POST http://127.0.0.1:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"packet_count": 15000, "port": 31337, "duration": 200, "byte_rate": 75000, "unusual_payload": 1}'
```

**Analyze normal traffic:**
```bash
curl -X POST http://127.0.0.1:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"packet_count": 100, "port": 443, "duration": 5, "byte_rate": 1200, "unusual_payload": 0}'
```

---

## Stopping the Server

To stop the API server:
- Press **CTRL+C** in the terminal where the server is running

OR

```bash
pkill -f "python main.py"
```

---

## Troubleshooting

### Problem: "python: command not found"
**Solution:** Try `python3` instead of `python`:
```bash
python3 -m venv venv
python3 main.py
```

### Problem: "Permission denied" when running start.sh
**Solution:** Make the script executable:
```bash
chmod +x start.sh
```

### Problem: "Port 8000 is already in use"
**Solution:** Either:
1. Stop the existing process: `pkill -f "python main.py"`
2. Or change the port in `main.py` (line 238): `uvicorn.run("main:app", host="127.0.0.1", port=8001, reload=True)`

### Problem: Import errors after installation
**Solution:** 
1. Make sure virtual environment is activated (you should see `(venv)` in prompt)
2. Reinstall dependencies:
```bash
pip install --upgrade pip
pip install fastapi uvicorn scikit-learn numpy pandas pydantic requests
```

### Problem: "Module not found" errors
**Solution:** Make sure you're in the correct directory and virtual environment is activated:
```bash
cd /path/to/ai-cyber-defense
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip list  # Check installed packages
```

### Problem: Can't access http://127.0.0.1:8000
**Solution:**
1. Verify server is running: `ps aux | grep python` (Linux/Mac) or Task Manager (Windows)
2. Check for error messages in the server terminal
3. Try `http://localhost:8000` instead

### Problem: Slow installation on Windows
**Solution:** This is normal. The packages (especially numpy and scikit-learn) are large.

---

## System Requirements

**Minimum:**
- RAM: 2 GB
- Disk Space: 500 MB (for dependencies)
- Python: 3.8+

**Recommended:**
- RAM: 4 GB or more
- Disk Space: 1 GB
- Python: 3.10+

---

## Project Structure

```
ai-cyber-defense/
├── main.py              # FastAPI application (main server)
├── threat_detector.py   # ML threat detection logic
├── test_api.py          # Automated test script
├── start.sh             # Quick start script (Linux/Mac)
├── data_utils.py        # Data loading utilities
├── train_model.py       # Model training script
├── requirements.txt     # Dependency list
├── README.md            # Project documentation
├── INSTALLATION.md      # This file
├── QUICKREF.txt         # Quick reference guide
├── venv/                # Virtual environment (created during setup)
├── data/                # Data directory (empty by default)
└── model/               # Model storage (empty by default)
```

---

## Next Steps

After successful installation:

1. ✅ Read [README.md](README.md) for detailed API documentation
2. ✅ Check [QUICKREF.txt](QUICKREF.txt) for quick command reference
3. ✅ Explore interactive docs at http://127.0.0.1:8000/docs
4. ✅ Run `python test_api.py` to see example usage
5. ✅ Integrate the API into your security monitoring tools

---

## Support

If you encounter issues not covered here:
1. Check the error message carefully
2. Ensure all installation steps were followed
3. Verify Python version: `python --version` (must be 3.8+)
4. Check that virtual environment is activated

---

## Quick Command Reference

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Install dependencies
pip install fastapi uvicorn scikit-learn numpy pandas pydantic requests

# Start server
python main.py

# Test API
python test_api.py

# Stop server
CTRL+C

# Deactivate virtual environment
deactivate
```

---

**Installation complete! Your AI Cyber Defense system is ready to detect threats.** 🛡️
