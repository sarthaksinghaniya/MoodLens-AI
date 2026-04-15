# sentiment-analysis-app
# A simple Flask web application for sentiment analysis

from flask import Flask, render_template, request, session, jsonify
from textblob import TextBlob
from datetime import datetime

# Initialize the Flask application
app = Flask(__name__)

# Configure secret key for session management
app.secret_key = 'sentiment-analysis-secret-key-2024'


def generate_explanation(polarity, subjectivity):
    """
    Generate a human-friendly explanation based on polarity and subjectivity scores.
    
    Args:
        polarity (float): Polarity score from -1 to 1
        subjectivity (float): Subjectivity score from 0 to 1
    
    Returns:
        str: Human-friendly explanation
    """
    # Determine sentiment description
    if polarity > 0.1:
        sentiment_desc = "positive"
    elif polarity < -0.1:
        sentiment_desc = "negative"
    else:
        sentiment_desc = "neutral"
    
    # Determine subjectivity description
    if subjectivity < 0.3:
        subjectivity_desc = "mostly objective"
    elif subjectivity < 0.7:
        subjectivity_desc = "moderately subjective"
    else:
        subjectivity_desc = "highly subjective"
    
    # Generate explanation
    explanations = [
        f"This text has a {sentiment_desc} tone and is {subjectivity_desc}.",
        f"The text appears {sentiment_desc} and feels {subjectivity_desc}.",
        f"This content shows {sentiment_desc} sentiment and is {subjectivity_desc}."
    ]
    
    # Use the first explanation for consistency
    return explanations[0]


def analyze_sentiment(text, include_emoji=True):
    """
    Analyze sentiment of given text and return comprehensive results.
    
    Args:
        text (str): Text to analyze
        include_emoji (bool): Whether to include emoji in sentiment label
    
    Returns:
        dict: Dictionary containing sentiment analysis results:
            - sentiment: Sentiment label (with/without emoji)
            - polarity: Polarity score (-1 to 1)
            - subjectivity: Subjectivity score (0 to 1)
            - explanation: Human-friendly explanation
    """
    # Perform sentiment analysis with TextBlob
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity
    
    # Determine sentiment label based on polarity score
    if polarity > 0.1:
        sentiment = 'Positive 😊' if include_emoji else 'Positive'
    elif polarity < -0.1:
        sentiment = 'Negative 😞' if include_emoji else 'Negative'
    else:
        sentiment = 'Neutral 😐' if include_emoji else 'Neutral'
    
    # Generate human-friendly explanation
    explanation = generate_explanation(polarity, subjectivity)
    
    return {
        'sentiment': sentiment,
        'polarity': round(polarity, 3),
        'subjectivity': round(subjectivity, 3),
        'explanation': explanation
    }


# Route for the home page - handles both GET and POST requests
@app.route('/', methods=['GET', 'POST'])
def index():
    """
    Handle the home page and form submission.
    GET: Display empty form
    POST: Process submitted text and display results or error
    """
    # Initialize variables to pass to template
    text = ''
    error = None
    sentiment = None
    polarity = None
    subjectivity = None
    explanation = None
    
    # Handle POST request (form submission)
    if request.method == 'POST':
        # Get text from textarea
        text = request.form.get('text', '').strip()
        
        # Validate input - check if text is empty
        if not text:
            error = '⚠️ Please enter some text to analyze. Even a short sentence will work!'
        else:
            # Perform sentiment analysis using helper function
            analysis_result = analyze_sentiment(text, include_emoji=True)
            sentiment = analysis_result['sentiment']
            polarity = analysis_result['polarity']
            subjectivity = analysis_result['subjectivity']
            explanation = analysis_result['explanation']
            
            # Store analysis in session history
            if 'analysis_history' not in session:
                session['analysis_history'] = []
            
            # Create new analysis entry
            new_analysis = {
                'text': text,
                'sentiment': sentiment,
                'polarity': polarity,
                'subjectivity': subjectivity,
                'timestamp': str(datetime.now().strftime('%H:%M'))
            }
            
            # Add to beginning of history and keep only last 5
            session['analysis_history'].insert(0, new_analysis)
            session['analysis_history'] = session['analysis_history'][:5]
            session.modified = True
    
    # Get analysis history from session
    analysis_history = session.get('analysis_history', [])
    
    # Render template with data
    return render_template(
        'index.html',
        text=text,
        error=error,
        sentiment=sentiment,
        polarity=polarity,
        subjectivity=subjectivity,
        explanation=explanation,
        analysis_history=analysis_history
    )


# API endpoint for sentiment analysis
@app.route('/api/analyze', methods=['POST'])
def api_analyze():
    """
    API endpoint for sentiment analysis.
    Accepts JSON POST request with 'text' field and returns analysis results.
    """
    try:
        # Get JSON data from request
        data = request.get_json()
        
        # Validate input
        if not data:
            return jsonify({
                'error': 'No JSON data provided',
                'message': 'Please send a JSON object with a "text" field'
            }), 400
        
        if 'text' not in data:
            return jsonify({
                'error': 'Missing text field',
                'message': 'Please include a "text" field in your JSON request'
            }), 400
        
        text = data.get('text', '').strip()
        
        if not text:
            return jsonify({
                'error': 'Empty text field',
                'message': 'Please provide some text to analyze'
            }), 400
        
        # Perform sentiment analysis using helper function
        analysis_result = analyze_sentiment(text, include_emoji=False)
        
        # Return JSON response
        return jsonify({
            'text': text,
            'sentiment': analysis_result['sentiment'],
            'polarity': analysis_result['polarity'],
            'subjectivity': analysis_result['subjectivity'],
            'explanation': analysis_result['explanation']
        })
        
    except Exception as e:
        return jsonify({
            'error': 'Internal server error',
            'message': f'An error occurred during analysis: {str(e)}'
        }), 500


# Main entry point
if __name__ == '__main__':
    import os
    # Detect if running on Render or Railway
    port = int(os.environ.get('PORT', 5000))
    host = '0.0.0.0' if os.environ.get('RENDER') or os.environ.get('RAILWAY_ENVIRONMENT') else '127.0.0.1'
    debug = not (os.environ.get('RENDER') or os.environ.get('RAILWAY_ENVIRONMENT'))
    
    # Production configuration
    # - Debug mode disabled in production
    # - Session secret key should be set via environment variable
    # - Host set to 0.0.0.0 for container compatibility
    app.run(debug=debug, host=host, port=port)
