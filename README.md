# 🎭 MoodLens AI - Advanced Sentiment Analysis Application

A sophisticated, production-ready Flask web application that provides real-time sentiment analysis using Natural Language Processing. Built with modern design principles and offering both web interface and REST API endpoints.

![Flask](https://img.shields.io/badge/Flask-2.3.3-green.svg)
![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![TextBlob](https://img.shields.io/badge/TextBlob-0.17.1-orange.svg)
![License](https://img.shields.io/badge/License-MIT-blue.svg)

## 📋 Table of Contents

- [🎯 Overview](#-overview)
- [✨ Features](#-features)
- [🛠️ Tech Stack](#️-tech-stack)
- [📁 Project Structure](#-project-structure)
- [🚀 Quick Start](#-quick-start)
- [🔧 Installation](#-installation)
- [🌐 API Documentation](#-api-documentation)
- [📊 How It Works](#-how-it-works)
- [📱 Screenshots](#-screenshots)
- [🔮 Configuration](#-configuration)
- [🧪 Testing](#-testing)
- [🚀 Deployment](#-deployment)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)

## 🎯 Overview

MoodLens AI is an intelligent sentiment analysis tool that processes text input to determine emotional tone, polarity, and subjectivity. The application leverages **TextBlob**, a powerful Natural Language Processing library, to provide accurate sentiment classification with real-time feedback.

### 🎨 Design Philosophy
- **Minimal & Clean**: Uncluttered interface focusing on functionality
- **Premium UX**: Smooth animations, thoughtful micro-interactions
- **Responsive**: Seamless experience across all devices
- **Professional**: Portfolio-ready design with attention to detail

## ✨ Features

### 🌐 Web Interface
- **Real-time Analysis**: Instant sentiment processing as you type
- **Visual Polarity Meter**: Interactive bar showing -1 to +1 range
- **Subjectivity Progress Bar**: Visual representation of objectivity scale
- **Color-coded Badges**: Green (Positive), Red (Negative), Gray (Neutral)
- **Human-friendly Explanations**: Contextual descriptions of results
- **Example Input Chips**: Quick-start samples for testing
- **Session History**: Stores last 5 analyses for reference
- **Clear/Reset Function**: One-click form reset
- **Empty States**: Helpful guidance for new users
- **Premium Animations**: Smooth transitions and hover effects

### 🔌 REST API
- **JSON Endpoint**: `/api/analyze` for programmatic access
- **Comprehensive Response**: Text, sentiment, scores, and explanations
- **Error Handling**: Proper validation and meaningful error messages
- **CORS Support**: Ready for frontend integration

### 🎨 Design Features
- **Modern Glass-morphism**: Subtle backdrop blur effects
- **Multi-layered Shadows**: Depth and sophistication
- **Smooth Transitions**: Cubic-bezier easing for natural movement
- **Responsive Grid**: Flexible layout system
- **Premium Typography**: Optimized readability and hierarchy

## 🛠️ Tech Stack

### Backend
- **Flask 2.3.3**: Lightweight, extensible web framework
- **TextBlob 0.17.1**: Simplified Text Processing for sentiment analysis
- **Python 3.8+**: Modern, feature-rich language
- **Session Management**: Secure client-side state storage

### Frontend
- **HTML5**: Semantic, accessible markup
- **CSS3**: Modern styling with animations
- **Vanilla JavaScript**: Lightweight, no dependencies
- **Responsive Design**: Mobile-first approach

### Development Tools
- **Git**: Version control and collaboration
- **Python Virtual Environment**: Dependency isolation

## 📁 Project Structure

```
sentiment-analyser/
├── app.py                 # Main Flask application with routes and logic
├── requirements.txt          # Python dependencies
├── static/
│   └── style.css          # Premium styling and animations
├── templates/
│   └── index.html         # Single-page application template
├── README.md              # Comprehensive documentation
├── SETUP_GUIDE.md         # Detailed setup instructions
└── DEPLOYMENT.md          # Production deployment guide
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Git (for cloning)

### One-Command Setup
```bash
git clone https://github.com/yourusername/sentiment-analyser.git
cd sentiment-analyser
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Visit `http://127.0.0.1:5000` to start analyzing!

## 🔧 Installation

### 1. Clone Repository
```bash
git clone https://github.com/yourusername/sentiment-analyser.git
cd sentiment-analyser
```

### 2. Create Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate (macOS/Linux)
source venv/bin/activate

# Activate (Windows CMD)
venv\Scripts\activate

# Activate (Windows PowerShell)
venv\Scripts\Activate.ps1
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Application
```bash
python app.py
```

The application will be available at `http://127.0.0.1:5000`

## 🌐 API Documentation

### Endpoint: `POST /api/analyze`

Analyzes text sentiment and returns comprehensive results.

#### Request Format
```json
{
  "text": "I love this amazing product!"
}
```

#### Response Format
```json
{
  "text": "I love this amazing product!",
  "sentiment": "Positive",
  "polarity": 0.625,
  "subjectivity": 0.75,
  "explanation": "This text has a positive tone and is highly subjective."
}
```

#### Response Fields
- **text**: Original input text
- **sentiment**: Classification (Positive/Negative/Neutral)
- **polarity**: Score from -1 (negative) to +1 (positive)
- **subjectivity**: Score from 0 (objective) to 1 (subjective)
- **explanation**: Human-readable analysis description

#### Error Responses
```json
{
  "error": "Empty text field",
  "message": "Please provide some text to analyze"
}
```

#### cURL Examples
```bash
# Positive sentiment
curl -X POST http://127.0.0.1:5000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"text": "This is absolutely wonderful!"}'

# Negative sentiment
curl -X POST http://127.0.0.1:5000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"text": "I hate this terrible experience."}'

# Error case
curl -X POST http://127.0.0.1:5000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"text": ""}'
```

## 📊 How It Works

### Sentiment Analysis Process

1. **Text Input**: User provides text via web form or API
2. **TextBlob Processing**: TextBlob analyzes the text using NLP
3. **Polarity Calculation**: Emotional tone (-1 to +1 scale)
4. **Subjectivity Assessment**: Objectivity vs subjectivity (0 to 1)
5. **Classification**: Based on polarity thresholds
6. **Explanation Generation**: Human-readable description created

### Classification Thresholds

The application uses scientifically-backed thresholds for sentiment classification:

#### Polarity Classification
- **Positive**: `polarity > 0.1`
  - Indicates optimistic, happy, or favorable language
  - Examples: "I love this!", "Amazing product!", "Great service"
  
- **Negative**: `polarity < -0.1`
  - Indicates pessimistic, sad, or unfavorable language
  - Examples: "I hate this", "Terrible experience", "Worst ever"
  
- **Neutral**: `-0.1 ≤ polarity ≤ 0.1`
  - Indicates balanced, factual, or neutral language
  - Examples: "The product is blue", "It has features", "Report received"

#### Subjectivity Scale
- **Objective** (`0.0 - 0.3`): Factual, unbiased, information-based
- **Moderately Subjective** (`0.3 - 0.7`): Mixed opinions and facts
- **Highly Subjective** (`0.7 - 1.0`): Personal opinions, emotions, experiences

### TextBlob Integration

TextBlob provides powerful NLP capabilities:

```python
from textblob import TextBlob

# Create TextBlob object
blob = TextBlob(text)

# Get sentiment scores
polarity = blob.sentiment.polarity      # -1 to 1
subjectivity = blob.sentiment.subjectivity  # 0 to 1

# Classification logic
if polarity > 0.1:
    sentiment = "Positive"
elif polarity < -0.1:
    sentiment = "Negative"
else:
    sentiment = "Neutral"
```

## 📱 Screenshots

### Desktop Experience
![Desktop View](screenshots/desktop-view.png)
*Clean, modern interface with premium styling and smooth interactions*

### Mobile Experience
![Mobile View](screenshots/mobile-view.png)
*Fully responsive design optimized for touch interactions*

### Analysis Results
![Analysis Results](screenshots/analysis-results.png)
*Comprehensive sentiment analysis with visual indicators and explanations*

### API Response
![API Response](screenshots/api-response.png)
*JSON API response with detailed sentiment analysis data*

## 🔮 Configuration

### Environment Variables
```bash
# Flask Configuration
FLASK_APP=app.py
FLASK_ENV=development
SECRET_KEY=your-secret-key-here

# Production Settings
FLASK_ENV=production
PORT=5000
```

### Customization Options
```python
# Sentiment thresholds (in app.py)
POSITIVE_THRESHOLD = 0.1
NEGATIVE_THRESHOLD = -0.1

# UI Colors (in style.css)
PRIMARY_COLOR = #667eea
SECONDARY_COLOR = #764ba2
SUCCESS_COLOR = #4caf50
ERROR_COLOR = #f44336
```

## 🧪 Testing

### Running Tests
```bash
# Run all tests
python -m pytest tests/

# Run specific test file
python -m pytest tests/test_api.py

# Run with coverage
python -m pytest --cov=app tests/
```

### Test Coverage
- Unit tests for sentiment analysis logic
- API endpoint testing with various inputs
- Error handling validation
- UI component testing
- Responsive design verification

## 🚀 Deployment

### Production Deployment

#### Heroku
```bash
# Install Heroku CLI
npm install -g heroku

# Deploy
heroku create your-app-name
git push heroku main
```

#### Vercel
```bash
# Install Vercel CLI
npm install -g vercel

# Deploy
vercel --prod
```

#### Docker
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .

EXPOSE 5000
CMD ["python", "app.py"]
```

```bash
# Build and run
docker build -t sentiment-analyzer .
docker run -p 5000:5000 sentiment-analyzer
```

## 🤝 Contributing

We welcome contributions! Here's how you can help:

### Development Workflow
1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes
4. Add tests if applicable
5. Commit your changes: `git commit -m 'Add amazing feature'`
6. Push to branch: `git push origin feature/amazing-feature`
7. Open a Pull Request

### Contribution Areas
- 🐛 Bug fixes and improvements
- ✨ New features and enhancements
- 📝 Documentation improvements
- 🎨 UI/UX enhancements
- 🧪 Test coverage improvements
- 🚀 Performance optimizations

### Code Style
- Follow PEP 8 guidelines
- Use descriptive variable names
- Add comments for complex logic
- Maintain clean, readable code

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **TextBlob** - For providing excellent sentiment analysis capabilities
- **Flask** - For the elegant web framework
- **Python Community** - For amazing libraries and tools

---

<div align="center">
  <p>Made with ❤️ by the MoodLens AI Team</p>
  <p>Transforming text into emotional intelligence</p>
</div>
