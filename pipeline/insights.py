from collections import defaultdict
from textblob import TextBlob

def talk_time(merged):
    times = defaultdict(float)
    for m in merged:
        times[m["speaker"]] += (m["end"] - m["start"])
    return times

def sentiment_per_speaker(merged):
    sentiments = defaultdict(list)
    for m in merged:
        polarity = TextBlob(m["text"]).sentiment.polarity
        sentiments[m["speaker"]].append(polarity)

    return {k: sum(v)/len(v) for k, v in sentiments.items()}
