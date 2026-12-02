import json
import os

import nltk
from flask import Flask
from nltk.sentiment import SentimentIntensityAnalyzer

# Let NLTK find the bundled sentiment/vader_lexicon.zip next to this file.
# NLTK doesn't search the app folder by default, so without this the
# analyzer fails to start with "Resource 'vader_lexicon' not found".
nltk.data.path.append(os.path.dirname(os.path.abspath(__file__)))

app = Flask("Sentiment Analyzer")

sia = SentimentIntensityAnalyzer()


@app.get('/')
def home():
    return "Welcome to the Sentiment Analyzer. \
    Use /analyze/text to get the sentiment"


@app.get('/analyze/<input_txt>')
def analyze_sentiment(input_txt):

    scores = sia.polarity_scores(input_txt)
    print(scores)
    pos = float(scores['pos'])
    neg = float(scores['neg'])
    neu = float(scores['neu'])
    res = "positive"
    print("pos neg nue ", pos, neg, neu)
    if (neg > pos and neg > neu):
        res = "negative"
    elif (neu > neg and neu > pos):
        res = "neutral"
    res = json.dumps({"sentiment": res})
    print(res)
    return res


if __name__ == "__main__":
    app.run(debug=True)
