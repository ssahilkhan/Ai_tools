import sys
import json

try:
    from textblob import TextBlob
    HAS_TEXTBLOB = True
except ImportError:
    HAS_TEXTBLOB = False


def analyze_sentiment(text):
    if not HAS_TEXTBLOB:
        return {"error": "textblob not installed. Install with: pip install textblob"}
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity
    if polarity > 0.1:
        label = "positive"
    elif polarity < -0.1:
        label = "negative"
    else:
        label = "neutral"
    return {
        "text": text,
        "polarity": round(polarity, 3),
        "subjectivity": round(subjectivity, 3),
        "label": label,
        "sentiment_score": round(polarity * 100, 1),
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python -m tools.sentiment_analyzer <text>")
        sys.exit(1)
    text = " ".join(sys.argv[1:])
    result = analyze_sentiment(text)
    print(json.dumps(result, indent=2))
