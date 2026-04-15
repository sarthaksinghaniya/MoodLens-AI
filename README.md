# Flask Sentiment Analysis App

A beginner-friendly web application to analyze the sentiment of any text using Python, Flask, and TextBlob.

---

## 📖 Overview
This project is a simple, modern web app that lets users paste or type any text (reviews, comments, tweets, etc.) and instantly see its sentiment (Positive, Negative, or Neutral), along with polarity and subjectivity scores. The app is designed for clarity, ease of use, and educational value.

---

## ✨ Features
- Clean, responsive web interface
- Real-time sentiment analysis
- Polarity and subjectivity scoring
- Clear error handling and input validation
- Beginner-friendly code and structure
- Mobile-friendly design

---

## 🛠️ Tech Stack
- **Python 3**
- **Flask** (web framework)
- **TextBlob** (NLP sentiment analysis)
- **HTML5/CSS3** (modern, responsive UI)

---

## 📁 Project Structure
```
sentiment-analyser/
├── app.py                # Main Flask application
├── requirements.txt      # Python dependencies
├── static/
│   └── style.css         # CSS styles
├── templates/
│   └── index.html        # Main HTML template
└── README.md             # Project documentation
```

---

## 🚀 Installation
1. **Clone the repository:**
   ```bash
   git clone <repo-url>
   cd sentiment-analyser
   ```
2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   # or, for macOS/Linux:
   python3 -m venv venv
   ```
3. **Activate the virtual environment:**
   - **Windows (CMD):**
     ```bash
     venv\Scripts\activate
     ```
   - **Windows (PowerShell):**
     ```bash
     venv\Scripts\Activate.ps1
     ```
   - **macOS/Linux:**
     ```bash
     source venv/bin/activate
     ```
4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## ▶️ How to Run
1. **Start the Flask app:**
   ```bash
   python app.py
   ```
2. **Open your browser and go to:**
   [http://127.0.0.1:5000/](http://127.0.0.1:5000/)

---

## 🧠 How Sentiment is Classified
- **Polarity**: Ranges from -1 (very negative) to +1 (very positive)
- **Subjectivity**: Ranges from 0 (objective) to 1 (subjective)
- **Classification Rules:**
  - **Positive**: Polarity > 0.1
  - **Negative**: Polarity < -0.1
  - **Neutral**: Otherwise

---

## 💡 Example Inputs & Outputs
| Input Text                                      | Sentiment | Polarity | Subjectivity |
|-------------------------------------------------|-----------|----------|--------------|
| I love this product! It works perfectly.        | Positive  | 0.625    | 0.6          |
| This is the worst experience I've ever had.     | Negative  | -1.0     | 1.0          |
| The car is blue and has four wheels.            | Neutral   | 0.0      | 0.0          |

---

## 🌱 Future Improvements
- Add support for more languages
- Visualize sentiment trends over time
- Export results as CSV or PDF
- Add user authentication for saving analyses
- Deploy to a cloud platform (Heroku, Vercel, etc.)
- Add unit and integration tests

---

## 📬 Contributions
Pull requests and suggestions are welcome! This project is designed for learning and sharing.

---

## © 2026 Your Name
