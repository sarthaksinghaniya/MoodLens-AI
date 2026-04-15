# sentiment-analysis-app
# A simple Flask web application for sentiment analysis

from flask import Flask, render_template, request
from textblob import TextBlob

# Initialize the Flask application
app = Flask(__name__)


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
    
    # Handle POST request (form submission)
    if request.method == 'POST':
        # Get text from textarea
        text = request.form.get('text', '').strip()
        
        # Validate input - check if text is empty
        if not text:
            error = 'Please enter some text to analyze.'
        else:
            # Perform sentiment analysis with TextBlob
            blob = TextBlob(text)
            polarity = blob.sentiment.polarity
            subjectivity = blob.sentiment.subjectivity
            
            # Determine sentiment label based on polarity score
            if polarity > 0.1:
                sentiment = 'Positive 😊'
            elif polarity < -0.1:
                sentiment = 'Negative 😞'
            else:
                sentiment = 'Neutral 😐'
    
    # Render template with data
    return render_template(
        'index.html',
        text=text,
        error=error,
        sentiment=sentiment,
        polarity=polarity,
        subjectivity=subjectivity
    )


# Main entry point
if __name__ == '__main__':
    import os
    # Detect if running on Render or Railway
    port = int(os.environ.get('PORT', 5000))
    host = '0.0.0.0' if os.environ.get('RENDER') or os.environ.get('RAILWAY_ENVIRONMENT') else '127.0.0.1'
    debug = not (os.environ.get('RENDER') or os.environ.get('RAILWAY_ENVIRONMENT'))
    app.run(debug=debug, host=host, port=port)
