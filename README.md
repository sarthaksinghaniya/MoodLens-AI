# Flask Sentiment Analysis Project

A simple Flask web application for sentiment analysis using TextBlob.

## Setup Instructions

### 1. Create a Virtual Environment

**On Windows (Command Prompt):**
```bash
python -m venv venv
```

**On Windows (PowerShell):**
```bash
python -m venv venv
```

**On macOS/Linux:**
```bash
python3 -m venv venv
```

### 2. Activate the Virtual Environment

**On Windows (Command Prompt):**
```bash
venv\Scripts\activate
```

**On Windows (PowerShell):**
```bash
venv\Scripts\Activate.ps1
```

**On macOS/Linux:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

Once the virtual environment is activated, install the required packages:

```bash
pip install -r requirements.txt
```

### 4. Run the Application

Start the Flask development server:

```bash
python app.py
```

The application will be available at `http://127.0.0.1:5000/`

## Dependencies

- **Flask** (2.3.0): Web framework for Python
- **TextBlob** (0.17.1): Natural Language Processing library for sentiment analysis

## Features

- Analyze sentiment of text input
- Get polarity score (-1 to 1)
- Get subjectivity score (0 to 1)
- Simple web interface

## Project Structure

```
sentiment-analyser/
├── app.py              # Main Flask application
├── requirements.txt    # Project dependencies
└── README.md          # This file
```
