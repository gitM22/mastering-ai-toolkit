# notebooks/03_spacy_ner_sentiment.py
import spacy
from spacy.pipeline import EntityRuler
import re
import pandas as pd
import os

os.makedirs('images', exist_ok=True)

nlp = spacy.load('en_core_web_sm')
ruler = EntityRuler(nlp, overwrite_ents=True)
patterns = [
    {"label":"PRODUCT","pattern":"Echo Dot"},
    {"label":"PRODUCT","pattern":"Kindle Paperwhite"},
    {"label":"BRAND","pattern":"Amazon"},
    {"label":"BRAND","pattern":"Samsung"}
]
ruler.add_patterns(patterns)
nlp.add_pipe(ruler, before='ner')

positive = set(["good","great","excellent","love","amazing","perfect","fast","helpful"])
negative = set(["bad","poor","disappointed","broken","hate","slow","terrible","drains"])

def rule_sentiment(text):
    tokens = re.findall(r"\b\w+\b", text.lower())
    pos = sum(1 for t in tokens if t in positive)
    neg = sum(1 for t in tokens if t in negative)
    if pos > neg: return "positive"
    elif neg > pos: return "negative"
    else: return "neutral"

# Load or sample reviews: you can use small CSV from Kaggle or create sample list
reviews = [
    "I love my new Kindle Paperwhite. Battery life is amazing and the screen is perfect for reading.",
    "The Echo Dot arrived broken and I'm disappointed. Amazon customer service was slow.",
    "Samsung phone battery drains too fast, very poor build."
]

results = []
for review in reviews:
    doc = nlp(review)
    ents = [(ent.text, ent.label_) for ent in doc.ents]
    sentiment = rule_sentiment(review)
    print("Review:", review)
    print("Entities:", ents)
    print("Sentiment:", sentiment)
    print("---")
    results.append({"review": review, "entities": ents, "sentiment": sentiment})

# Save results for report
import json
with open('images/spacy_ner_sentiment_results.json','w') as f:
    json.dump(results,f,indent=2)
