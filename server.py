"""
Flask Web Application for AI Emotion Detector

This Flask application provides a REST API endpoint for emotion detection
analysis of text input. It serves as the web interface for the EmotionDetection
package functionality.
"""

from flask import Flask, request, jsonify
from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)


@app.route('/emotion', methods=['GET'])
def analyze_emotion():
    """
    Analyze emotion from provided text query parameter.

    This endpoint accepts a GET request with a 'text' query parameter
    containing the text to be analyzed for emotions. It returns a JSON
    response with emotion scores and the dominant emotion.

    Query Parameters:
        text (str): The text to analyze for emotions.

    Returns:
        JSON: Dictionary containing emotion scores and dominant emotion
        or error message if input is invalid.

        Success Response (200):
            {
                "anger": float,
                "disgust": float,
                "fear": float,
                "joy": float,
                "sadness": float,
                "dominant_emotion": string
            }

        Error Response (400):
            {
                "error": "Invalid text. Please try again!"
            }

    Status Codes:
        200: Successful analysis
        400: Missing or invalid text parameter
    """
    # Get text parameter from query string
    text = request.args.get('text')

    # Validate that text parameter exists and is not empty
    if text is None or text.strip() == '':
        return jsonify({
            "error": "Invalid text. Please try again!"
        }), 400

    # Call emotion_detector function
    result = emotion_detector(text)

    # Check if result contains error
    if 'error' in result:
        return jsonify({
            "error": "Invalid text. Please try again!"
        }), 400

    # Return successful response with emotion analysis
    return jsonify(result), 200


@app.route('/', methods=['GET'])
def welcome():
    """
    Welcome endpoint for API documentation.

    Returns:
        JSON: Welcome message and API usage instructions.
    """
    return jsonify({
        "welcome": "Emotion Detection API",
        "instructions": "Use GET /emotion?text=your_text_here",
        "version": "1.0.0"
    }), 200


@app.errorhandler(404)
def not_found(error):
    """
    Handle 404 Not Found errors.

    Args:
        error: The error object from Flask.

    Returns:
        JSON: Error message with 404 status code.
    """
    return jsonify({
        "error": "Endpoint not found. Use GET /emotion?text=your_text_here"
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """
    Handle 500 Internal Server Error.

    Args:
        error: The error object from Flask.

    Returns:
        JSON: Error message with 500 status code.
    """
    return jsonify({
        "error": "Internal server error. Please try again later."
    }), 500


if __name__ == '__main__':
    app.run(host='localhost', port=5000, debug=True)
