# sentiment-analysis-app
# A simple Flask web application for sentiment analysis

from flask import Flask, render_template, request, jsonify
from textblob import TextBlob

# Initialize the Flask application
app = Flask(__name__)


# Route for the home page
@app.route('/')
def home():
    """
    Render the home page template.
    This route handles GET requests to the root URL.
    """
    return render_template('index.html')


# Route for sentiment analysis
@app.route('/analyze', methods=['POST'])
def analyze():
    """
    Analyze the sentiment of provided text.
    Accepts POST requests with text data and returns sentiment analysis results.
    """
    # Get text from the request
    data = request.get_json()
    text = data.get('text', '')
    
    # Validate input
    if not text or text.strip() == '':
        return jsonify({'error': 'Please provide text to analyze'}), 400
    
    # Perform sentiment analysis using TextBlob
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity
    
    # Determine sentiment label based on polarity
    if polarity > 0.1:
        sentiment = 'Positive 😊'
    elif polarity < -0.1:
        sentiment = 'Negative 😞'
    else:
        sentiment = 'Neutral 😐'
    
    # Return analysis results
    return jsonify({
        'sentiment': sentiment,
        'polarity': round(polarity, 3),
        'subjectivity': round(subjectivity, 3)
    })


# Main entry point
if __name__ == '__main__':
    # Run the Flask development server
    app.run(debug=True, host='127.0.0.1', port=5000)
