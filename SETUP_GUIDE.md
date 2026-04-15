# Flask Sentiment Analysis Project - Setup Guide

## Dependencies

This project requires:
- **Flask** (3.0.0) - Web framework for Python
- **TextBlob** (0.17.1) - Natural Language Processing library for sentiment analysis

Both are listed in `requirements.txt`.

---

## Setup Instructions

### Step 1: Create a Virtual Environment

Virtual environments isolate project dependencies from your system Python.

#### On Windows (Command Prompt):
```bash
python -m venv venv
```

#### On Windows (PowerShell):
```bash
python -m venv venv
```

#### On macOS/Linux:
```bash
python3 -m venv venv
```

---

### Step 2: Activate the Virtual Environment

After creating the virtual environment, you must activate it before installing packages.

#### On Windows (Command Prompt):
```bash
venv\Scripts\activate
```

#### On Windows (PowerShell):
```bash
venv\Scripts\Activate.ps1
```

**Note:** If you get an execution policy error in PowerShell, run:
```bash
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### On macOS/Linux:
```bash
source venv/bin/activate
```

**Verification:** You should see `(venv)` at the beginning of your terminal prompt when activated.

---

### Step 3: Install Project Dependencies

Once the virtual environment is activated, install all required packages from `requirements.txt`:

```bash
pip install -r requirements.txt
```

This command will install:
- Flask 3.0.0
- TextBlob 0.17.1

---

### Step 4: Run the Application

Start the Flask development server:

```bash
python app.py
```

**Expected Output:**
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

Open your web browser and navigate to: **http://127.0.0.1:5000/**

---

## Project Structure

```
sentiment-analyser/
├── app.py                 # Main Flask application
├── requirements.txt       # Python package dependencies
├── SETUP_GUIDE.md        # This setup guide
├── templates/
│   └── index.html        # Web interface
└── static/
    └── style.css         # Styling
```

---

## Quick Reference Commands

### Complete Setup (Windows - Command Prompt):
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

### Complete Setup (Windows - PowerShell):
```bash
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

### Complete Setup (macOS/Linux):
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

---

## Deactivating the Virtual Environment

When you're done working on the project, deactivate the virtual environment:

```bash
deactivate
```

---

## Troubleshooting

### Issue: `python` command not found
**Solution:** Use `python3` instead (common on macOS/Linux)

### Issue: Permission denied or execution policy error (PowerShell)
**Solution:** Run the PowerShell command above to allow script execution

### Issue: `ModuleNotFoundError: No module named 'flask'`
**Solution:** Ensure your virtual environment is activated and run `pip install -r requirements.txt`

### Issue: Port 5000 already in use
**Solution:** The app uses port 5000 by default. Either:
- Stop other applications using port 5000, or
- Modify the port in `app.py`: `app.run(debug=True, port=5001)`

---

## Additional Commands

### Upgrade pip (recommended):
```bash
pip install --upgrade pip
```

### List installed packages:
```bash
pip list
```

### Generate updated requirements.txt:
```bash
pip freeze > requirements.txt
```

---

## Project Features

- **Home Route (`/`)**: Displays the sentiment analysis interface
- **Analysis Endpoint (`/analyze`)**: Processes text and returns sentiment metrics
  - **Sentiment**: Positive, Negative, or Neutral classification
  - **Polarity**: Score from -1 (very negative) to +1 (very positive)
  - **Subjectivity**: Score from 0 (objective) to 1 (subjective)

---

For more information, see the project's main README.md file.
