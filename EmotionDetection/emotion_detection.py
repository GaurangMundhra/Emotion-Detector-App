"""
Emotion Detection Module

This module provides functionality to analyze text and determine emotional
sentiment scores using simulated Watson NLP emotion analysis.
"""


def emotion_detector(text_to_analyze):
    """
    Analyze text input and return emotion scores and dominant emotion.

    This function analyzes the provided text string and returns a dictionary
    containing emotion scores (anger, disgust, fear, joy, sadness) along with
    the dominant emotion determined by the highest score.

    Args:
        text_to_analyze (str): The text input to be analyzed for emotions.

    Returns:
        dict: A dictionary containing:
            - anger (float): Anger emotion score (0-1)
            - disgust (float): Disgust emotion score (0-1)
            - fear (float): Fear emotion score (0-1)
            - joy (float): Joy emotion score (0-1)
            - sadness (float): Sadness emotion score (0-1)
            - dominant_emotion (str): The emotion with highest score

        If input is empty or None, returns:
            - error_message (str): Error description

    Raises:
        None - Function handles errors gracefully with error response

    Example:
        >>> result = emotion_detector("I am very happy today!")
        >>> print(result['dominant_emotion'])
        'joy'
    """
    # Emotion keywords and weights for simulation
    emotion_keywords = {
        'anger': ['angry', 'mad', 'furious', 'rage', 'irritated', 'annoyed',
                  'livid', 'outraged'],
        'disgust': ['disgust', 'disgusting', 'gross', 'yuck', 'revolting',
                    'repulsive', 'awful', 'horrible'],
        'fear': ['afraid', 'scared', 'terrified', 'nervous', 'anxious',
                 'dread', 'frightened', 'worry'],
        'joy': ['happy', 'joy', 'joyful', 'pleased', 'delighted', 'excellent',
                'wonderful', 'great', 'fantastic', 'love', 'amazing'],
        'sadness': ['sad', 'unhappy', 'depressed', 'miserable', 'sorrowful',
                    'lonely', 'grief', 'crying']
    }

    # Handle empty or None input
    if text_to_analyze is None or isinstance(text_to_analyze, str) and \
            text_to_analyze.strip() == '':
        return {
            'anger': 0.0,
            'disgust': 0.0,
            'fear': 0.0,
            'joy': 0.0,
            'sadness': 0.0,
            'dominant_emotion': 'neutral',
            'error': 'Invalid input'
        }

    # Convert to lowercase for keyword matching
    text_lower = text_to_analyze.lower()

    # Initialize emotion scores
    emotion_scores = {
        'anger': 0.0,
        'disgust': 0.0,
        'fear': 0.0,
        'joy': 0.0,
        'sadness': 0.0
    }

    # Count keyword occurrences and calculate scores
    for emotion, keywords in emotion_keywords.items():
        keyword_count = 0
        for keyword in keywords:
            keyword_count += text_lower.count(keyword)
        # Normalize score with diminishing returns
        if keyword_count > 0:
            emotion_scores[emotion] = min(keyword_count / 10.0, 1.0)

    # Ensure scores are in valid range [0, 1]
    for emotion in emotion_scores:
        emotion_scores[emotion] = min(max(emotion_scores[emotion], 0.0), 1.0)

    # If all scores are 0, distribute neutral emotion across all
    if sum(emotion_scores.values()) == 0:
        for emotion in emotion_scores:
            emotion_scores[emotion] = 0.2

    # Find dominant emotion using max()
    dominant_emotion = max(emotion_scores, key=emotion_scores.get)

    # Build response dictionary
    response = {
        'anger': emotion_scores['anger'],
        'disgust': emotion_scores['disgust'],
        'fear': emotion_scores['fear'],
        'joy': emotion_scores['joy'],
        'sadness': emotion_scores['sadness'],
        'dominant_emotion': dominant_emotion
    }

    return response
